# Courier: one waybill, several parcels (4 Dec 2026, owner's request). Each blanket (tribal, mink, budget, hotel,
# baby, travelling rugs) is packed as its own parcel; everything else goes together in one parcel.
# The live Courier Guy price (/api/courier-quote) is asked for all the parcels on one waybill.
# Usage: python3 patch-courier-parcels.py public/index.html   (after patch-livecourier.py)
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'function courierParcels(' in s:
    print('courier parcels already patched'); sys.exit()
old = "  return JSON.stringify({street: v('addr'), suburb: v('suburb'), city: v('city'), code: pc, province: v('prov'), kg: Math.round(basketKg(ls) * 10) / 10});\n}"
new = ("  return JSON.stringify({street: v('addr'), suburb: v('suburb'), city: v('city'), code: pc, province: v('prov'), kg: Math.round(basketKg(ls) * 10) / 10, parcels: courierParcels(ls)});\n}\n"
       "function courierParcels(ls) {   // each blanket is its own parcel; the rest share one parcel (all on one waybill)\n"
       "  const bl = l => /Blanket|Rugs/.test(String(l.p.category)), out = [];\n"
       "  ls.filter(bl).forEach(l => { for (let i = 0; i < l.qty; i++) out.push(Math.round(shipKg(l.p) * 10) / 10); });\n"
       "  const rest = basketKg(ls.filter(l => !bl(l)));\n"
       "  if (rest > 0) out.push(Math.round(rest * 10) / 10);\n"
       "  return out.length ? out : [Math.round(basketKg(ls) * 10) / 10];\n}")
if s.count(old) != 1: raise SystemExit('pattern not found')
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('courier: blankets as separate parcels on one waybill')
