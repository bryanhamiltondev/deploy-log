#!/usr/bin/env python3
"""djc-logguard - prepend-only guard for deploy-log LOG.md.
Usage: log-append-guard.py OLD.md NEW.md EXPECTED_ADDED
Asserts: header identical, old entries-tail is exact suffix of new tail,
heading count = old + EXPECTED_ADDED, size grew. Exit 1 on any fail.
Born from truncations 19d81a37 + d6bdd95e. NasarHayat (Coder Legion) invariant."""
import sys, pathlib
old_p, new_p, added = sys.argv[1], sys.argv[2], int(sys.argv[3])
old = pathlib.Path(old_p).read_bytes().decode()
new = pathlib.Path(new_p).read_bytes().decode()
j = old.find('\n## ')
assert j > 0, 'FAIL: old file has no entries'
oh, ot = old[:j+1], old[j+1:]
k = new.find('\n## ')
assert k > 0, 'FAIL: new file has no entries'
nh, nt = new[:k+1], new[k+1:]
checks = [
    ('header identical', nh == oh),
    ('old tail exact suffix of new tail', nt.endswith(ot)),
    ('heading count = old + added', new.count('\n## ') == old.count('\n## ') + added),
    ('new larger than old', len(new) > len(old)),
]
ok = True
for name, passed in checks:
    print(('PASS ' if passed else 'FAIL ') + name)
    ok = ok and passed
print('GUARD', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
