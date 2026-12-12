"""Shared, opt-in research execution utilities. Original evidence is read-only."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
TESTS = ('t1', 't2', 't3', 't3r')
SYSTEMS = ('CLAUDE', 'GEMINI', 'GPT', 'KIMI', 'TELEGRAPH')


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def digest(obj):
    return hashlib.sha256(encode(obj)).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def records(kind, test):
    with (ROOT / 'benchmark' / kind / f'{test}.jsonl').open(encoding='utf-8') as f:
        return [json.loads(line) for line in f]


def index(rows, *keys):
    result = {tuple(row[k] for k in keys): row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f'Duplicate keys: {keys}')
    return result


def atomic_json(path, obj):
    with tempfile.NamedTemporaryFile(mode='wb', dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(encode(obj) + b'\n')
            f.flush()
            os.fsync(f.fileno())
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)


def file_hashes(paths):
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}


def verify_archive():
    subprocess.run([sys.executable, str(ROOT / 'benchmark/verify.py')], check=True, cwd=ROOT, stdout=sys.stderr)


def parser(description):
    p = argparse.ArgumentParser(description=description)
    p.add_argument('--test', choices=(*TESTS, 'all'), required=True, help='Original execution / locked contract version.')
    p.add_argument('--suite', choices=('standard', 'commercial'))
    p.add_argument('--case', action='append', help='Exact case ID; repeat to select multiple cases.')
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--dry-run', action='store_true', help='Validate inputs and show coverage; no network or output files.')
    mode.add_argument('--execute', action='store_true', help='Explicitly enable billable model calls.')
    p.add_argument('--model', default=os.getenv('SA_MODEL'))
    p.add_argument('--base-url', default=os.getenv('SA_BASE_URL'), help='OpenAI-compatible API base, e.g. https://api.openai.com/v1')
    p.add_argument('--api-key-env', default='SA_API_KEY', help='Environment variable name; never a literal key.')
    p.add_argument('--no-auth', action='store_true', help='Explicit opt-in for unauthenticated endpoints.')
    p.add_argument('--out', type=Path, help='New output directory, or the same directory to resume an identical run.')
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--max-requests', type=int, help='Maximum selected records attempted in this invocation (not a dollar cap).')
    p.add_argument('--max-output-tokens', type=int, default=16000)
    p.add_argument('--token-parameter', choices=('max_tokens', 'max_completion_tokens'), default='max_tokens')
    p.add_argument('--temperature', type=float, help='Omit by default to use the provider default.')
    p.add_argument('--timeout', type=float, default=300)
    p.add_argument('--retries', type=int, default=0, help='Additional attempts for transient HTTP/network errors; may incur duplicate charges.')
    p.add_argument('--json-mode', action='store_true', help='Request response_format=json_object (only if supported by endpoint).')
    return p


def settings(a):
    if not (1 <= a.workers <= 32 and 0 <= a.retries <= 5 and a.max_output_tokens > 0 and a.timeout > 0):
        raise ValueError('Invalid workers, retries, token limit or timeout')
    if a.max_requests is not None and a.max_requests < 1:
        raise ValueError('--max-requests must be positive')
    if a.temperature is not None and not 0 <= a.temperature <= 2:
        raise ValueError('--temperature must be between 0 and 2')
    if not a.execute:
        return None
    if not a.model or not a.base_url or not a.out:
        raise ValueError('--execute requires --model, --base-url and --out (or model/base URL environment variables)')
    u = urllib.parse.urlsplit(a.base_url)
    if (u.scheme != 'https' and not (u.scheme == 'http' and u.hostname in ('localhost', '127.0.0.1', '::1'))) or not u.hostname or u.username or u.password or u.query or u.fragment:
        raise ValueError('Use an HTTPS API base URL (HTTP only for localhost), without embedded credentials or query/fragment')
    if not a.no_auth and not os.getenv(a.api_key_env):
        raise ValueError(f'Set {a.api_key_env} or explicitly use --no-auth')
    return {'model': a.model, 'base_url': a.base_url.rstrip('/'), 'max_output_tokens': a.max_output_tokens,
            'token_parameter': a.token_parameter, 'temperature': a.temperature, 'json_mode': a.json_mode,
            'timeout': a.timeout, 'retries': a.retries, 'no_auth': a.no_auth}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class ModelError(Exception):
    pass


class Client:
    def __init__(self, config, key):
        self.config = config
        self.key = key

    def call(self, messages, *, allow_length=False):
        c = self.config
        body = {'model': c['model'], 'messages': messages, c['token_parameter']: c['max_output_tokens']}
        if c['temperature'] is not None:
            body['temperature'] = c['temperature']
        if c['json_mode']:
            body['response_format'] = {'type': 'json_object'}
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}
        if self.key:
            headers['Authorization'] = 'Bearer ' + self.key
        started = utc()
        tick = time.monotonic()
        for attempt in range(c['retries'] + 1):
            try:
                request = urllib.request.Request(c['base_url'] + '/chat/completions', data=encode(body), headers=headers, method='POST')
                with urllib.request.build_opener(NoRedirect()).open(request, timeout=c['timeout']) as r:
                    raw = r.read(32 * 1024 * 1024 + 1)
                    if len(raw) > 32 * 1024 * 1024:
                        raise ModelError('API response exceeded 32 MiB; no grade accepted')
                result = json.loads(raw)
                choice = result['choices'][0]
                content = choice['message'].get('content')
                if choice['message'].get('refusal') or choice['message'].get('tool_calls'):
                    raise ModelError('Evaluator refused or attempted a tool call')
                if choice.get('finish_reason') not in (('stop', 'length') if allow_length else ('stop',)) or not isinstance(content, str) or not content.strip():
                    raise ModelError('Model response incomplete, empty, or unsupported finish_reason; no result accepted')
                return content, {'requested_model': c['model'], 'reported_model': result.get('model'),
                                 'provider_response_id': result.get('id'), 'system_fingerprint': result.get('system_fingerprint'),
                                 'usage': result.get('usage'), 'finish_reason': choice.get('finish_reason'), 'attempts': attempt + 1, 'started_at': started,
                                 'finished_at': utc(), 'elapsed_seconds': round(time.monotonic()-tick, 3)}
            except urllib.error.HTTPError as e:
                if e.code not in (408, 429, 500, 502, 503, 504) or attempt == c['retries']:
                    raise ModelError(f'HTTP {e.code} after {attempt+1} attempt(s)') from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                if attempt == c['retries']:
                    raise ModelError(f'Network/timeout failure after {attempt+1} attempt(s): {type(e).__name__}') from None
            except (KeyError, IndexError, TypeError, json.JSONDecodeError):
                raise ModelError('Malformed API response') from None
            time.sleep(min(30, 2 ** attempt) + random.random())
        raise AssertionError('unreachable')


def choose_cases(a, test):
    all_cases = index(records('requests', test), 'case_id')
    if a.case:
        missing = set(a.case) - {k[0] for k in all_cases}
        if missing:
            raise ValueError(f'Unknown case IDs: {sorted(missing)}')
    return {k[0]: v for k, v in all_cases.items() if (not a.case or k[0] in a.case) and (not a.suite or v['suite'] == a.suite)}


def test_ids(a):
    return TESTS if a.test == 'all' else (a.test,)


def plan(items):
    from collections import Counter
    if not items:
        raise ValueError('Selection contains no records')
    counts = Counter((x['test'], x['suite'], x['system']) for x in items)
    for key, n in sorted(counts.items()):
        print(*key, n)
    print(f'Selected {len(items)} records; {sum(x.get("http_status", 200)!=200 for x in items)} original non-200 records retained.')


@contextlib.contextmanager
def run_directory(path, manifest):
    path = path.resolve()
    # Only a dedicated runs/ subtree is allowed inside the repository.
    if path == ROOT or (ROOT in path.parents and ROOT / 'runs' not in path.parents):
        raise ValueError('Output must be outside the repository or inside runs/<new-run>')
    path.mkdir(parents=True, exist_ok=True)
    lock = path / '.lock'
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise ValueError('Run directory locked; check that no process is active before removing a stale .lock') from None
    try:
        with os.fdopen(fd, 'w') as f:
            f.write(str(os.getpid()))
        m = path / 'manifest.json'
        if m.exists():
            old = read_json(m)
            if old['identity'] != digest(manifest) or old['configuration'] != manifest:
                raise ValueError('Resume configuration/input hashes differ; choose a new output directory')
        else:
            if any(p != lock for p in path.iterdir()):
                raise ValueError('Refusing to initialise a non-empty output directory')
            atomic_json(m, {'identity': digest(manifest), 'created_at': utc(), 'configuration': manifest})
        (path / 'records').mkdir(exist_ok=True)
        (path / 'errors').mkdir(exist_ok=True)
        yield path
    finally:
        lock.unlink(missing_ok=True)


def execute_items(path, items, a, worker, validate_saved):
    def key(item):
        return digest([item['test'], item['case_id'], item['system']])
    saved = {}
    pending = []
    for item in items:
        name = key(item)
        dest = path / 'records' / (name + '.json')
        if dest.exists():
            result = read_json(dest)
            validate_saved(item, result)
            saved[name] = result
        else:
            pending.append(item)
    if a.max_requests is not None:
        pending = pending[:a.max_requests]
    def task(item):
        name = key(item)
        error_path = path / 'errors' / (name + '.json')
        try:
            result = worker(item)
            validate_saved(item, result)
            atomic_json(path / 'records' / (name + '.json'), result)
            error_path.unlink(missing_ok=True)
            return name, result
        except Exception as exc:
            # Never include API secrets or echoed request bodies in error logs.
            msg = str(exc) if isinstance(exc, ModelError) else type(exc).__name__
            atomic_json(error_path, {'test': item['test'], 'case_id': item['case_id'], 'system': item['system'], 'error': msg, 'at': utc()})
            print(f'FAILED {item["test"]}/{item["case_id"]}/{item["system"]}: {msg}', file=sys.stderr)
            return name, None
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        for name, result in pool.map(task, pending):
            if result is not None:
                saved[name] = result
    return [saved[key(i)] for i in items if key(i) in saved]
