# Basket note: show "Courier from R150" instead of the basket weight (7 Dec 2026)
import sys
p=sys.argv[1]; s=open(p).read()
old="`${basketKg(ls).toFixed(1)} kg by courier${"
new="`Courier from ${R(COURIER_MIN)}${"
if new in s: print('already'); sys.exit()
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s); print('ok')
