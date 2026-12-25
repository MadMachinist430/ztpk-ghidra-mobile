#!/usr/bin/env python3
"""Papertrail: append-only evidence log for Ghidra orchestration runs.

PoC: every analysis run emits JSONL entries with SHA-256 of the binary,
tool/version, timestamps, and SEEN/INFERRED/UNKNOWN evidence tags.
Nothing is ever overwritten — the trail is the proof.
"""
import hashlib, json, os, sys, time

TRAIL = os.environ.get('PAPERTRAIL_LOG', os.path.expanduser('~/papertrail.jsonl'))

def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(chunk), b''):
            h.update(blk)
    return h.hexdigest()

def emit(binary, tool, evidence, extra=None):
    entry = {
        'ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'event': 'ghidra_analysis',
        'binary': os.path.basename(binary),
        'sha256': sha256_file(binary),
        'tool': tool,
        'evidence': evidence,  # SEEN | INFERRED | UNKNOWN
        'extra': extra or {},
    }
    with open(TRAIL, 'a') as f:
        f.write(json.dumps(entry) + '\n')
    return entry

if __name__ == '__main__':
    # PoC self-test: emit from an existing SEEN dump if present
    binary = sys.argv[1] if len(sys.argv) > 1 else '/bin/ls'
    e = emit(binary, 'ghidra-harness/12.2', 'SEEN', {'poc': True})
    print(json.dumps(e, indent=2))
    print('TRAIL:', TRAIL)
