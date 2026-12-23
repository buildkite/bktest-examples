import gzip
import json
import os
from pathlib import Path
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


eligible = os.environ['BUILDKITE_PARALLEL_JOB'] == '0'
calls = []


class EligibilityAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        assert self.path == '/v1/dependencies/eligibility', self.path
        assert self.headers['Authorization'].startswith('Bearer ')
        calls.append('eligibility')
        self.send_response(204 if eligible else 403)
        self.end_headers()
        if not eligible:
            self.wfile.write(b'{"reason":"untrusted_by_policy"}')

    def do_POST(self):
        assert self.path == '/v1/dependencies', self.path
        assert self.headers['Authorization'].startswith('Bearer ')
        payload = gzip.decompress(self.rfile.read(int(self.headers['Content-Length'])))
        assert any(json.loads(line).get('result') == 'passed' for line in payload.splitlines())
        calls.append('upload')
        self.send_response(202)
        self.end_headers()


with tempfile.TemporaryDirectory() as work, ThreadingHTTPServer(('127.0.0.1', 0), EligibilityAPI) as api:
    work = Path(work)
    cli = work / 'bktest'
    subprocess.run(['git', 'clone', '--quiet', '--depth', '1', '--branch', 'te-8279-jest-upload-eligibility',
                    'https://github.com/buildkite/bktest.git', str(cli)], check=True)
    source = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=cli, text=True).strip()
    assert source == os.environ['BKTEST_PROOF_COMMIT'], source
    subprocess.run(['mise', 'exec', 'go@1.27.3', '--', 'go', 'build', '-o', str(work / 'bktest-bin'), './cmd/bktest'],
                   cwd=cli, check=True)
    package = subprocess.check_output(['npm', 'pack', '--quiet', '--pack-destination', str(work), str(cli / 'test-collector-javascript')], text=True).strip()
    subprocess.run(['npm', 'install', '--no-save', '--no-audit', str(work / package)], check=True)

    thread = threading.Thread(target=api.serve_forever, daemon=True)
    thread.start()
    env = {**os.environ, 'BUILDKITE_SOURCE': 'webhook',
           'BUILDKITE_TEST_ENGINE_RECORD_DEPENDENCIES': '1',
           'BUILDKITE_TEST_ENGINE_DEPENDENCY_RECORD_DIR': str(work / 'records')}
    try:
        subprocess.run([str(work / 'bktest-bin'), 'run', '--upload-base-url', f'http://127.0.0.1:{api.server_port}'], env=env, check=True)
    finally:
        api.shutdown()
    records = list((work / 'records').rglob('*.json'))
    assert calls == (['eligibility', 'upload'] if eligible else ['eligibility']), calls
    assert bool(records) == eligible, records
    print(f'PASS: eligible={eligible}, {len(records)} dependency records, requests={calls}')
