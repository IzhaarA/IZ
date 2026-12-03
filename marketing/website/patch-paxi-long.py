# Long items off PAXI (3 Dec 2026, owner's request): PEP/PAXI rejected a parcel with a 90cm Metal Church Stick.
# Church sticks 60cm and longer can't go by PAXI (courier or collect only); 40cm and 50cm still can.
# Usage: python3 patch-paxi-long.py public/index.html   (after patch-paxi.py)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'paxiTooLong(' in s:
    print('paxi long items already patched'); sys.exit()
def sub(old, new):
    global s
    if s.count(old) != 1: raise SystemExit(f'pattern found {s.count(old)} times: ' + old[:80])
    s = s.replace(old, new)
sub("function paxiBags(ls) {\n  if (!ls.length) return null;\n",
    "function paxiTooLong(l) { return /^CHS-/.test(l.v && l.v.id || '') && parseInt(l.v.label) >= 60; }   // church sticks 60cm+ don't fit PAXI bags\n"
    "function paxiBags(ls) {\n  if (!ls.length) return null;\n  if (ls.some(paxiTooLong)) return null;\n")
sub("'Not available for this basket (no trunks or mink boxes)'",
    "'Not available for this basket (no trunks, mink boxes or church sticks 60cm and longer)'")
open(P, 'w', encoding='utf-8').write(s)
print('PAXI: church sticks 60cm+ blocked')
