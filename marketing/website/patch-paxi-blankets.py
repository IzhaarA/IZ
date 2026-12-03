# Max 2 blankets per big PAXI bag (3 Dec 2026, owner's request: two Basotho blankets only just fitted one big bag).
# 3 blankets = 2 big bags, 5 = 3 big bags, etc. Any small-bag part of the order becomes a big bag too.
# Usage: python3 patch-paxi-blankets.py public/index.html   (after patch-paxi.py and patch-delivery-prices.py)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'max 2 blankets per big PAXI bag' in s:
    print('paxi blankets already patched'); sys.exit()
old = "  if (rem > 5 || (rem > 0 && blanket)) { bags++; cost += PAXI_BIG; } else if (rem > 0) { bags++; cost += PAXI_STD; }\n  return { bags, cost };"
new = ("  if (rem > 5 || (rem > 0 && blanket)) { bags++; cost += PAXI_BIG; } else if (rem > 0) { bags++; cost += PAXI_STD; }\n"
       "  const nBl = ls.filter(l => /Blanket|Rugs/.test(String(l.p.category))).reduce((a, l) => a + l.qty, 0), needBig = Math.ceil(nBl / 2);   // max 2 blankets per big PAXI bag\n"
       "  if (needBig > bags) { bags = needBig; cost = needBig * PAXI_BIG; }\n"
       "  return { bags, cost };")
if s.count(old) != 1: raise SystemExit('pattern not found')
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('PAXI: max 2 blankets per big bag')
