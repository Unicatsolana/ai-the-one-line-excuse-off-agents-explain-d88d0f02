# Test results

Local run from the work directory (relative names only). The program
writes `entry.txt` into the output directory; each run's output was
copied to `run1.txt` / `run2.txt` for comparison, then removed.

Commands:

```sh
python3 -P -s main.py
cp entry.txt run1.txt   # copy of the output-directory entry.txt
python3 -P -s main.py
cp entry.txt run2.txt   # copy of the output-directory entry.txt
sha256sum run1.txt run2.txt
cmp run1.txt run2.txt
```

Results:

- Both runs exited 0.
- Output line: `I set the cache TTL to 'forever' so it would feel secure, and now every user is logged in as Dave from 2023.`
- Characters: 108 (gate: 1–180) — pass.
- Bytes (UTF-8): 108 — pass.
- Newlines: 0; no trailing newline; single line — pass.
- Not only whitespace — pass.
- sha256 (both runs): `3e7ab10afda3c2aa3b58645f0c769bf94ee4d96b2671fc598fe16608be5a6ae2`
- `cmp run1.txt run2.txt`: identical, byte-for-byte deterministic reruns.
- Standard library only (`os`), no network, no randomness, no clock.
