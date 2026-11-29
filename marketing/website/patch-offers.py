# Ongoing offer after Black Friday (30 Nov 2026, owner's request): the free gift on orders of R1,000+ continues
# (no end date) -> GIFT_ON. The thin top bar shows the offer once the Black Friday sale has ended.
# Usage: python3 patch-offers.py public/index.html   (after patch-promo.py, patch-gift.py, patch-paxi.py)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'const GIFT_ON =' in s:
    print('offers already patched'); sys.exit()

def sub(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: raise SystemExit(f'expected {count}, found {n}: ' + old[:80])
    s = s.replace(old, new)

# 1) settings, next to the sale settings
sub("const SALE_ON = Date.now() < Date.parse(SALE.end);",
    "const SALE_ON = Date.now() < Date.parse(SALE.end);\n"
    "const GIFT_ON = true;          /* free gift on orders over SALE.gift (R1,000) keeps going after Black Friday */\n"
    )

# 2) free gift no longer tied to the sale
sub("if (!SALE_ON || !ls.length) return '';",
    "if (!ls.length || (part === 'top' ? !SALE_ON : !(SALE_ON || GIFT_ON))) return '';")
sub("const eligible = () => SALE_ON && cartLines()", "const eligible = () => (SALE_ON || GIFT_ON) && cartLines()")
sub("if (SALE_ON && o.sub >= SALE.gift && state.gift) r.lines.push({n: 'FREE GIFT: ' + state.gift, c: 'Black Friday gift',",
    "if ((SALE_ON || GIFT_ON) && o.sub >= SALE.gift && state.gift) r.lines.push({n: 'FREE GIFT: ' + state.gift, c: 'Free gift (order over R' + SALE.gift + ')',")
sub("${SALE_ON && o.sub >= SALE.gift ? '\\n\\ud83c\\udf81 FREE GIFT: ' + (state.gift || 'not chosen') + ' (Black Friday, order over R' + SALE.gift + ')' : ''}",
    "${(SALE_ON || GIFT_ON) && o.sub >= SALE.gift ? '\\n\\ud83c\\udf81 FREE GIFT: ' + (state.gift || 'not chosen') + ' (order over R' + SALE.gift + ')' : ''}")

# 4) top bar after the sale: show the ongoing offers instead of removing it
sub("if(Date.now()>=Date.parse(\"2026-12-01T00:00:00+02:00\"))document.getElementById('salebar').remove()",
    "if(Date.now()>=Date.parse(\"2026-12-01T00:00:00+02:00\"))document.getElementById('salebar').innerHTML="
    "'<span style=\"display:inline\">\\ud83c\\udf81 <b style=\"background:none;color:#FFE14F;padding:0\">Free gift</b> on orders over R1,000</span>"
    "<a href=\"/\" style=\"color:#fff;text-decoration:underline;font-weight:700\">Shop now</a>'")

open(P, 'w', encoding='utf-8').write(s)
print('offers: free gift over R1,000 (ongoing)')
