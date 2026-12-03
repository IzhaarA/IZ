# Card orders: make sure the order details reach the shop before the customer goes to PayFast (3 Dec 2026).
# MWO-0054 was paid by card but the Netlify "orders" form email never arrived: the form was sent at the same moment
# the page left for PayFast, so the browser could drop it. Now the order form is sent and confirmed first (max 4s),
# and the "NEW ORDER" email (the same one EFT/WhatsApp orders send) goes out too, before the redirect.
# Usage: python3 patch-cardorder-email.py public/index.html
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'order details reach the shop before PayFast' in s:
    print('card order email already patched'); sys.exit()
def sub(old, new):
    global s
    if s.count(old) != 1: raise SystemExit(f'pattern found {s.count(old)} times: ' + old[:80])
    s = s.replace(old, new)
# logOrder returns its request so it can be awaited
sub("    fetch('/', {method: 'POST', keepalive: true, headers: {'Content-Type': 'application/x-www-form-urlencoded'},\n      body: new URLSearchParams(d).toString()}).catch(() => {});\n  } catch (e) {}\n}",
    "    return fetch('/', {method: 'POST', keepalive: true, headers: {'Content-Type': 'application/x-www-form-urlencoded'},\n      body: new URLSearchParams(d).toString()}).catch(() => {});\n  } catch (e) {}\n}")
sub("  logOrder(o);\n", "  const logged = logOrder(o);\n")
sub("  payfast(o);\n}", "  // order details reach the shop before PayFast: wait for the order form (max 4s) and send the NEW ORDER email\n"
    "  try { notifyOrder(o); } catch (e) {}\n"
    "  await Promise.race([logged, new Promise(r => setTimeout(r, 4000))]);\n"
    "  payfast(o);\n}")
open(P, 'w', encoding='utf-8').write(s)
print('card orders: order form confirmed + NEW ORDER email before PayFast')
