# New delivery prices from 1 Dec 2026 00:00 SAST (owner's request, 30 Nov 2026):
#   PAXI standard bag R65 -> R75, big bag R125 -> R140; courier never below R150 ("from R150").
# The JS switches by date, so uploading this before midnight changes nothing for customers until 1 Dec.
# The "starts at R..." wording (CONFIG.shipping.band1) is set to 150 only with --band1 (run that from 1 Dec).
# Usage: python3 patch-delivery-prices.py public/index.html [--band1]   (after patch-paxi.py)
import sys, re
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
def sub(old, new):
    global s
    if s.count(old) != 1: raise SystemExit(f'pattern found {s.count(old)} times: ' + old[:80])
    s = s.replace(old, new)
if 'const NEW_DELIVERY =' not in s:
    sub("const PAXI_EXCLUDE = ['Steeltrunks', 'Mink Blankets'];",
        "const NEW_DELIVERY = Date.now() >= Date.parse('2026-12-01T00:00:00+02:00');   /* new delivery prices from 1 Dec 2026 */\n"
        "const PAXI_STD = NEW_DELIVERY ? 75 : 65, PAXI_BIG = NEW_DELIVERY ? 140 : 125, COURIER_MIN = NEW_DELIVERY ? 150 : 0;\n"
        "const PAXI_EXCLUDE = ['Steeltrunks', 'Mink Blankets'];")
    sub("let bags = big, cost = big * 125;", "let bags = big, cost = big * PAXI_BIG;")
    sub("{ bags++; cost += 125; } else if (rem > 0) { bags++; cost += 65; }", "{ bags++; cost += PAXI_BIG; } else if (rem > 0) { bags++; cost += PAXI_STD; }")
    sub("return row ? Math.ceil(row[1] + TCG_MARKUP) : null;", "return row ? Math.max(COURIER_MIN, Math.ceil(row[1] + TCG_MARKUP)) : null;")
    print('delivery: PAXI R75/R140 and courier from R150, switching on 1 Dec 2026')
else:
    print('delivery prices already patched')
if '--band1' in sys.argv:
    n = len(re.findall(r'band1: *137\b', s))
    s = re.sub(r'band1: *137\b', 'band1: 150', s)
    print('band1 -> 150' if n else 'band1 already changed')
open(P, 'w', encoding='utf-8').write(s)
