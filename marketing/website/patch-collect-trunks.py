# Collection from the shop only for steeltrunks (6 Dec 2026, owner's request). Every other order is PAXI or courier:
# the "Collect from our shop" choice is hidden at checkout unless the basket has a steeltrunk, and the delivery
# texts no longer offer free collection. Usage: python3 patch-collect-trunks.py public/index.html (after the checkout patches)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'collection only for steeltrunks' in s:
    print('collect already patched'); sys.exit()
def sub(old, new, n=1):
    global s
    if s.count(old) != n: raise SystemExit(f'expected {n}, found {s.count(old)}: ' + old[:80])
    s = s.replace(old, new)
# checkout: hide collect unless there is a trunk; fall back to courier, not collect
sub("  if (trunk && f.ship.value !== 'collect') {",
    "  collectChoice.style.display = trunk ? '' : 'none';   // collection only for steeltrunks\n"
    "  if (!trunk && f.ship.value === 'collect') { f.querySelector('input[name=ship][value=courier]').checked = true; collectChoice.classList.remove('on'); courierChoice.classList.add('on'); }\n"
    "  if (trunk && f.ship.value !== 'collect') {")
sub("  if (pax === null && f.ship.value === 'paxi') {\n    f.querySelector('input[name=ship][value=collect]').checked = true;\n    paxiChoice.classList.remove('on'); collectChoice.classList.add('on');\n  }",
    "  if (pax === null && f.ship.value === 'paxi') {\n    const to = trunk ? 'collect' : 'courier';\n    f.querySelector('input[name=ship][value=' + to + ']').checked = true;\n    paxiChoice.classList.remove('on'); (trunk ? collectChoice : courierChoice).classList.add('on');\n  }")
sub("if (mode === 'paxi' && paxiCost(ls) === null) mode = 'collect';",
    "if (mode === 'paxi' && paxiCost(ls) === null) mode = hasTrunk(ls) ? 'collect' : 'courier';\n  if (mode === 'collect' && !hasTrunk(ls)) mode = 'courier';")
sub("<b>Collect from our shop</b><span>Free · Marabastad, Pretoria · we'll message you when it's ready</span>",
    "<b>Collect from our shop</b><span>Steeltrunks are collection only · Marabastad, Pretoria · we'll message you when it's ready</span>")
# texts
sub(" — we’ll quote you on delivery · free if you collect`", " — we’ll quote you on delivery`")
sub("} kg by courier · free if you collect from the shop${", "} kg by courier${")
sub("You're welcome to collect orders from the shop at no charge — choose “collect” at checkout.", "We deliver anywhere in South Africa by PAXI or courier. Steeltrunks are collection only.")
sub(" You can also collect from our shop at no charge. Orders are dispatched", " Orders are dispatched")
sub("<p>You can also collect from our shop in ${esc(CONFIG.address)} at no charge — we'll message you when your order is ready.</p>",
    "<p>Steeltrunks are collection only, from our shop in ${esc(CONFIG.address)} — we'll message you when your order is ready.</p>")
sub("Orders leave within 2–5 working days of payment. You can also collect from our shop in ${esc(CONFIG.address)} at no charge.`)",
    "Orders leave within 2–5 working days of payment. You can also choose PAXI to your nearest PEP store.`)")
sub(" Choose <b>collect from our shop</b> above if you\\u2019d rather pay by EFT now.`", "`")
open(P, 'w', encoding='utf-8').write(s)
print('collection only for steeltrunks')
