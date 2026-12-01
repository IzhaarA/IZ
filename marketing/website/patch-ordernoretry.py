# Order numbers (1 Dec 2026): a customer's phone missed the counter once and got a backup MK... number.
# Now the page tries /api/next-order up to 4 times (with short waits) before using the backup number.
# Usage: python3 patch-ordernoretry.py public/index.html
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'for (let t = 0; t < 4; t++)' in s:
    print('order number retry already patched'); sys.exit()
old = """  try {
    const r = await fetch('/api/next-order', {method: 'POST'});
    if (r.ok) { const j = await r.json(); if (j && j.no) return j.no; }
  } catch (e) {}
  return orderNo();"""
new = """  for (let t = 0; t < 4; t++) {
    try {
      const r = await fetch('/api/next-order', {method: 'POST'});
      if (r.ok) { const j = await r.json(); if (j && j.no) return j.no; }
    } catch (e) {}
    await new Promise(res => setTimeout(res, 700 * (t + 1)));
  }
  return orderNo();"""
if s.count(old) != 1: raise SystemExit('pattern not found')
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('order number: up to 4 tries before the backup number')
