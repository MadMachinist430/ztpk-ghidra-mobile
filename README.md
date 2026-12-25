# ztpk-ghidra-mobile

Custom orchestration layer add-on for mobile Ghidra (Termux ARM64),
with an append-only **papertrail** evidence log for proof-of-concept
execution. Owner project — MadMachinist430.

## Components
- `papertrail/papertrail.py` — JSONL evidence emitter (binary SHA-256,
  tool version, timestamps, SEEN/INFERRED/UNKNOWN tags). Append-only.
- `orchestrate/` — coming: desk↔phone run coordination (desk harness
  `~/tools/ghidra-harness` on Ubuntu; mobile Ghidra 11.0 DEV ARM64
  tarball on C: `parts for vibe` and the phone).

## PoC status (2026-12-25)
- Papertrail emitter VERIFIED on desk: emitted SEEN entry for /bin/ls
  (sha256 5f38b5ed…), trail at ~/papertrail.jsonl.
- Desk harness verified: /bin/true (82 fns), /bin/ls (18,632 fns,
  302 imports, cache f84e76ea4da1e0c4).
- Mobile run PENDING: phone off-LAN at last check; tarball not staged.

## Rules
- Evidence law: SEEN/INFERRED/UNKNOWN on everything.
- Papertrail is append-only; no deletion of trail entries.
