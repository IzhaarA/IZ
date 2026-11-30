# Live courier price at checkout (30 Nov 2026, owner's request): once the customer has typed street, city and a 4-digit
# postal code, the page asks /api/courier-quote (The Courier Guy's real price for that address, surcharges like
# "High risk" included, + 10%). Until it answers, or if it fails, the old rate card is used. Never below COURIER_MIN.
# Usage: python3 patch-livecourier.py public/index.html   (after patch-delivery-prices.py)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'function liveCourier(' in s:
    print('live courier already patched'); sys.exit()
def sub(old, new, count=1):
    global s
    if s.count(old) != count: raise SystemExit(f'expected {count}, found {s.count(old)}: ' + old[:80])
    s = s.replace(old, new)
sub("function shipCost(ls, zone) {\n  const kg = basketKg(ls);\n  if (!kg) return 0;\n  if (CONFIG.shipping.quoteOverKg && kg > CONFIG.shipping.quoteOverKg) return null;      // too heavy to price automatically\n",
    "function shipCost(ls, zone) {\n  const kg = basketKg(ls);\n  if (!kg) return 0;\n  if (CONFIG.shipping.quoteOverKg && kg > CONFIG.shipping.quoteOverKg) return null;      // too heavy to price automatically\n"
    "  if (!zone) { const lq = liveCourier(ls); if (lq) return Math.max(typeof COURIER_MIN === 'number' ? COURIER_MIN : 0, lq); }\n")
sub("const ZONE_LABEL = {",
    "/* live Courier Guy price for the address typed at checkout (cached per address + weight) */\n"
    "const LIVEQ = {}; let liveTimer = null;\n"
    "function liveKey(ls) {\n"
    "  const f = document.getElementById('coForm'); if (!f || !f.postal || !document.getElementById('checkout').classList.contains('open')) return null;\n"
    "  const v = n => String((f[n] && f[n].value) || '').trim(), pc = v('postal').replace(/\\D/g, '');\n"
    "  if (!v('addr') || !v('city') || pc.length !== 4) return null;\n"
    "  return JSON.stringify({street: v('addr'), suburb: v('suburb'), city: v('city'), code: pc, province: v('prov'), kg: Math.round(basketKg(ls) * 10) / 10});\n"
    "}\n"
    "function liveCourier(ls) {\n"
    "  const k = liveKey(ls); if (!k) return null;\n"
    "  if (k in LIVEQ) return LIVEQ[k] === 'wait' ? null : LIVEQ[k];\n"
    "  clearTimeout(liveTimer);\n"
    "  liveTimer = setTimeout(() => { if (k in LIVEQ) return; LIVEQ[k] = 'wait';\n"
    "    const b = JSON.parse(k); b.value = ls.reduce((a, l) => a + l.total, 0);\n"
    "    fetch('/api/courier-quote', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(b)})\n"
    "      .then(r => r.ok ? r.json() : null).then(j => { LIVEQ[k] = j && j.price > 0 ? j.price : null; }).catch(() => { LIVEQ[k] = null; })\n"
    "      .finally(() => { try { renderCheckout(); } catch (e) {} });\n"
    "  }, 700);\n"
    "  return null;\n"
    "}\n"
    "function liveState(ls) { const k = liveKey(ls); return !k ? 'none' : !(k in LIVEQ) || LIVEQ[k] === 'wait' ? 'wait' : LIVEQ[k] ? 'live' : 'fail'; }\n"
    "const ZONE_LABEL = {")
# before placing a courier order, wait for the live price (so the customer never pays the rate-card price by accident)
sub("function liveState(ls) {",
    "async function liveReady(ls) {\n"
    "  const k = liveKey(ls); if (!k) return;\n"
    "  clearTimeout(liveTimer);\n"
    "  for (let i = 0; i < 40 && LIVEQ[k] === 'wait'; i++) await new Promise(r => setTimeout(r, 250));\n"
    "  if (k in LIVEQ && LIVEQ[k] !== 'wait') return;\n"
    "  LIVEQ[k] = 'wait'; const b = JSON.parse(k); b.value = ls.reduce((a, l) => a + l.total, 0);\n"
    "  try { const r = await fetch('/api/courier-quote', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(b)}); const j = r.ok ? await r.json() : null; LIVEQ[k] = j && j.price > 0 ? j.price : null; }\n"
    "  catch (e) { LIVEQ[k] = null; }\n"
    "  try { renderCheckout(); } catch (e) {}\n"
    "}\n"
    "function liveState(ls) {")
sub("  if (mode === 'courier' && shipCost(ls) === null) pay = 'whatsapp';   // over the weight cap: quote first\n",
    "  if (mode === 'courier') await liveReady(ls);                       // live Courier Guy price for this address\n"
    "  if (mode === 'courier' && shipCost(ls) === null) pay = 'whatsapp';   // over the weight cap: quote first\n")
# address fields re-price when the customer leaves them
for n in ('addr', 'suburb', 'city'):
    sub(f'name="{n}" autocomplete=', f'name="{n}" onchange="renderCheckout()" autocomplete=')
# delivery line under the courier choice
sub("`${R(csh)} · ${basketKg(ls).toFixed(1)} kg · ${courierZone() && String(f.postal.value).replace(/\\D/g, '').length === 4 ? 'The Courier Guy, ' + ZONE_LABEL[courierZone()] : 'enter your postal code for the exact price'}`",
    "`${R(csh)} · ${basketKg(ls).toFixed(1)} kg · ${(st => st === 'live' ? 'The Courier Guy, price for your address' : st === 'wait' ? 'checking the price for your address…' : courierZone() && String(f.postal.value).replace(/\\D/g, '').length === 4 ? 'The Courier Guy, ' + ZONE_LABEL[courierZone()] : 'enter your street address and postal code for the exact price')(liveState(ls))}`")
open(P, 'w', encoding='utf-8').write(s)
print('live courier price at checkout')
