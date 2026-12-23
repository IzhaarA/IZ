"""Sold-out products for makkies.co.za.
Usage: python3 patch-soldout.py public/index.html   (safe to re-run; it rewrites the sold-out list each time)

Edit SOLD_OUT below. A product code (e.g. CH-5009) marks every colour/size of that product sold out;
an option code (e.g. CH-5009-02) marks only that option. Find codes on the product page ("Code ...")."""
import sys

SOLD_OUT = [
    # Oval necklaces, all colours (23 Dec 2026)
    "PBN-E17",
    "PBN-E37",
    "PBN-E09",
    "PBN-04",
    "PBN-05",
    "PBN-E66CL",
    "PBN-07",
    "PBN-08",
    "PBN-E78",
    "PBN-E77",
    "PBN-E68CL",
    "PBN-E66",
    "PBN-13",
    "PBN-E36",
    "PBN-E61",
    "PBN-E67CL",
    "PBN-E23",
    "PBN-E64",
    "PBN-E06",
    "PBN-E15",
    "PBN-E29",
    # CH-5009 Cerise Pink: back in stock 11 Dec 2026
    "CH-44-8/0",     # Opaque Light Green 44, size 8/0
    "CH-5003-6/0",   # Pearly White 5003, size 6/0
    "CH-5004-8/0",   # Cream Pearl 5004, size 8/0
    # Czech Glass Seed Beads (19 Oct 2026)
    "CZ-00050-32/0-L",                        # Transparent Crystal 32/0 loose
    "CZ-03590-1/0-S",                         # Black Stripes on Chalk White 1/0 strung
    "CZ-07631",                               # Rose Terra Sfinx (all)
    "CZ-13780-8/0-L", "CZ-13780-11/0-L",      # Opaque Dark Brown 8/0 loose and 11/0 loose
    "CZ-23040-8/0-S",                         # Opaque Dark Violet 8/0 strung
    "CZ-28020-8/0-S",                         # Opaque Violet Sfinx 8/0 strung (9 Nov 2026)
    "CZ-33060-1/0-L",                         # Opaque Royal Blue 1/0 loose
    "CZ-33070-8/0-L",                         # Opaque Dark Blue 8/0 loose (30 Nov 2026; strung in stock)
    "CZ-38220",                               # Opaque Teal Sfinx (all)
    "CZ-46112",                               # Shell Yellow/Brown Luster (all; loose sold out 1 Dec 2026)
    "CZ-47185",                               # Shell Yellow/White Luster (all)
    "CZ-47112",                               # Shell Yellow Luster (all, 30 Nov 2026)
    "CZ-49102-8/0-S", "CZ-49102-11/0-S",      # Hematite strung (8/0 and 11/0)
    # CZ-53250 Opaque Bright Green loose 3/0, 5/0, 8/0: back in stock 23 Nov 2026
    "CZ-53410-8/0-L",                         # Opaque Light Green 8/0 loose
    "CZ-58230",                               # Opaque Pale Green Sfinx (all)
    "CZ-58430-8/0-S",                         # Opaque Olive Green Sfinx 8/0 strung
    "CZ-67150-3/0-S", "CZ-67150-8/0-S",       # Aquamarine Silver Lined 3/0 strung and 8/0 strung
    "CZ-68020", "CZ-68050", "CZ-68130",       # Light Turquoise / Turquoise / Green Turquoise Sfinx (all)
    "CZ-83130-32/0-S",                        # Opaque Yellow 32/0 strung
    "CZ-88130",                               # Opaque Golden Yellow Sfinx (all)
    "CZ-93110",                               # Opaque Orange (all)
    "CZ-93140-11/0-L",                        # Opaque Dark Orange 11/0 loose
    "CZ-98170-8/0-S",                         # Opaque Red Coral Sfinx 8/0 strung (8/0 loose back 31 Oct)
    # Tribal blankets
    "TRB-015",                                # Matlama, all colours (19 Dec 2026)
    "TRB-011",                                # Seannamarena, all colours (3 Dec 2026)
    "TRB-024",                                # Mohodu, all colours (18 Dec 2026)
    "TRB-013", "TRB-017", "TRB-018",          # Morena, Linare, Pitseng, all colours (18 Dec 2026)
    "TRB-014",                                # Sefate, all colours (18 Dec 2026)
    "TRB-016",                                # Motlatsi, all colours (18 Dec 2026)
    # Kharetse (18 Dec 2026): only Black/Nat/Scarlet (12), Black/Yolk/Natural (08) and Yolk/Natural/Cobalt (01) left
    "TRB-019-02", "TRB-019-03", "TRB-019-04", "TRB-019-05", "TRB-019-06", "TRB-019-07",
    "TRB-019-09", "TRB-019-10", "TRB-019-11", "TRB-019-13", "TRB-019-14", "TRB-019-15", "TRB-019-16",
    # Moshoeshoe (18 Dec 2026): only Black/Peacock/Natural (02), Scarlet/Cobalt/Blk/Brown (04), Brown/Cobalt/Yolk (08), Brown/Pink/Peacock (11) left
    "TRB-026-01", "TRB-026-03", "TRB-026-05", "TRB-026-06", "TRB-026-07", "TRB-026-09", "TRB-026-10",
    # Victoria (18 Dec 2026): only Black/Light Grey/Silver (09), Black/Scarlet/Natural (10, 21), Black/Silver/Peacock (11, 19),
    # Black/Orange/Yolk (16), Brown/Blk/Yolk/Gold (17) left
    "TRB-012-01", "TRB-012-02", "TRB-012-03", "TRB-012-04", "TRB-012-05", "TRB-012-06", "TRB-012-07", "TRB-012-08",
    "TRB-012-12", "TRB-012-13", "TRB-012-14", "TRB-012-15", "TRB-012-18", "TRB-012-20", "TRB-012-22", "TRB-012-23", "TRB-012-24",
    "WHS-001",                                # Plastic 2 Pipe Ndebele Whistle (7 Dec 2026)
    # Lamberets (18 Dec 2026): only Maroon, Navy, Royal Blue, Emerald Green, Black and Pink left
    "LMB-001", "LMB-003",                     # Bottle Green, Mustard
    # Plastic beads
    "PBO-E61",                                # E61 Sweet Pink, 8mm Oval
    # Ndebele
    "TEK-001",                                # Beaded Tekkies (all sizes)
    # Towels
    "TWL-003",                                # Block Bath Towel (9 Nov 2026)
]

p = sys.argv[1]
h = open(p, encoding="utf-8").read()

def one(old, new, count=1):
    global h
    n = h.count(old)
    if n != count: sys.exit(f"expected {count} match(es), found {n}: {old[:80]!r}")
    h = h.replace(old, new)

LIST = "const SOLD_OUT = " + repr(SOLD_OUT).replace("'", '"') + ";   // sold-out product or option codes (see patch-soldout.py)\n"
# in-stock options are listed before sold-out ones on the product page (safe to re-run)
OPTS = "${p.variants.map((x, i) => `<button class=\"var ${x === v"
if OPTS in h:
    h = h.replace(OPTS, "${p.variants.map((x, i) => [x, i]).sort((a, b) => a[0].soldOut - b[0].soldOut).map(([x, i]) => `<button class=\"var ${x === v", 1)

if "const SOLD_OUT = " in h:
    s = h.index("const SOLD_OUT = "); e = h.index("\n", s) + 1
    h = h[:s] + LIST + h[e:]
    open(p, "w", encoding="utf-8").write(h); print("updated sold-out list", p, SOLD_OUT); sys.exit(0)

# 1) the list, applied before card prices are worked out (prices come from options still in stock)
INIT = LIST + ("PRODUCTS.forEach(p => { p.variants.forEach(v => { v.soldOut = SOLD_OUT.includes(p.id) || SOLD_OUT.includes(v.id); }); "
               "p.soldOut = p.variants.every(v => v.soldOut); });\n")
one("PRODUCTS.forEach(p => { const pr = p.variants.map(v => v.price).filter(x => x != null);",
    INIT + "PRODUCTS.forEach(p => { const av = p.variants.filter(v => !v.soldOut), pr = (av.length ? av : p.variants).map(v => v.price).filter(x => x != null);")

# 2) cards: grey photo + "Sold out" label (shop grid and home-page featured cards)
one("""<article class="card" onclick="openProduct('${p.id}')\"""",
    """<article class="card${p.soldOut ? ' soldout' : ''}" onclick="openProduct('${p.id}')\"""", 2)
one("""<div class="ph ${fitContain(p) ? 'bead' : ''}">""",
    """<div class="ph ${fitContain(p) ? 'bead' : ''}">${p.soldOut ? '<span class="sold">Sold out</span>' : ''}""", 2)

# 3) sold-out products go to the end of every list
one("  return list;\n}\nfunction renderGrid", "  return list.filter(p => !p.soldOut).concat(list.filter(p => p.soldOut));\n}\nfunction renderGrid")

# 4) product page: open on the cheapest option in stock; grey out sold-out options; WhatsApp instead of Add to basket
one("cur = {p, v: p.variants.reduce((a, x) => x.price < a.price ? x : a), qty: 1, gi: 0};",
    "cur = {p, v: (p.variants.filter(x => !x.soldOut).length ? p.variants.filter(x => !x.soldOut) : p.variants).reduce((a, x) => x.price < a.price ? x : a), qty: 1, gi: 0};")
one("""<button class="var ${x === v ? 'on' : ''}" onclick=""", """<button class="var ${x === v ? 'on' : ''}${x.soldOut ? ' so' : ''}" onclick=""")
one("""alt="">` : ''}${esc(x.label)}</button>`).join('')}""",
    """alt="">` : ''}${esc(x.label)}${x.soldOut ? '<small>sold out</small>' : ''}</button>`).join('')}""")
one("""<div class="bigprice num">${R(v.price)}</div>""",
    """<div class="bigprice num${v.soldOut ? ' so' : ''}">${R(v.price)}${v.soldOut ? '<span class="soldtag">Sold out</span>' : ''}</div>""")
s = h.index("""      <div class="row"><div class="qty"><button onclick="cur.qty=Math.max(1,cur.qty-1)""")
e = h.index("""Add to basket</button></div>""", s) + len("""Add to basket</button></div>""")
buy = h[s:e]
h = h[:s] + ("""      ${v.soldOut ? `<div class="soldbox"><b>${p.soldOut ? 'This product is sold out' : 'This option is sold out'}</b><span>${p.soldOut ? 'We’re waiting on new stock.' : 'Choose another option above, or ask us when it’s back.'}</span>"""
             """<a class="btn" href="https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent('Hi, please let me know when ' + fullName(p) + (!p.soldOut && p.variants.length > 1 ? ' (' + v.label + ')' : '') + ' is back in stock. ' + productURL(p.id))}" target="_blank" rel="noopener">WhatsApp us when it’s back</a></div>` : `"""
             + buy.strip() + "`}") + h[e:]

# 5) never let a sold-out option into the basket (also clears it from baskets saved earlier)
one("function addToCart(id, qty) {",
    "function addToCart(id, qty) { const so = PRODUCTS.some(p => p.variants.some(v => v.id === id && v.soldOut)); if (so) { toast('Sorry, that’s sold out'); return; }")
one("buildNav(); renderCart(); renderGrid();",
    "{ const n = state.cart.length; state.cart = state.cart.filter(l => !PRODUCTS.some(p => p.variants.some(v => v.id === l.id && v.soldOut))); if (state.cart.length < n) { save(); setTimeout(() => toast('Something in your basket has sold out and was removed'), 800); } }\n"
    "buildNav(); renderCart(); renderGrid();")

# 6) styles
CSS = """<style id="soldout-style">
.card.soldout .ph img{opacity:.5}
.card.soldout .tag{display:none}
.card.soldout .price b{color:var(--muted)}
.card .sold{position:absolute;right:10px;top:10px;z-index:2;background:var(--ink);color:#fff;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:4px}
.var.so{color:var(--muted);background:#F4F2EE;border-style:dashed}
.var.so img{filter:grayscale(1);opacity:.6}
.var small{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--scarlet);margin-left:2px}
.bigprice.so{color:var(--muted);display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.soldtag{font-family:'Source Sans 3',system-ui,sans-serif;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:#fff;padding:5px 10px;border-radius:5px}
.soldbox{margin-top:12px;padding:14px 16px;border:1px solid var(--line);border-radius:10px;background:var(--bg);display:flex;flex-direction:column;gap:4px}
.soldbox b{color:var(--ink);font-size:15.5px}
.soldbox span{font-size:14px;color:var(--muted)}
.soldbox .btn{margin-top:10px;align-self:flex-start;background:#1F7A3A;color:#fff;text-decoration:none}
</style>
"""
h = h.replace("</head>", CSS + "</head>", 1)

open(p, "w", encoding="utf-8").write(h)
print("patched", p, SOLD_OUT)
