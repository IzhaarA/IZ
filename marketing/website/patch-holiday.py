# Festive closing notice above the free-gift bar (Dec 2026).
# Shows until we reopen on 11 Jan 2027, then hides itself.
# Usage: python3 patch-holiday.py public/index.html
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'id="holidaybar"' in s:
    print('holiday notice already patched'); sys.exit()
anchor = '<div class="salebar" id="salebar">'
if anchor not in s:
    raise SystemExit('salebar not found')
BAR = ('<div class="holidaybar" id="holidaybar">\U0001F384 <b>Festive break:</b> we\'re closed from 30 December and back on 11 January. '
       '<span>Order by <em>29 December</em> and we\'ll send your parcel before we close \U0001F64F\U0001F3FD</span></div>'
       '<script>if(Date.now()>=Date.parse("2027-01-11T00:00:00+02:00"))document.getElementById(\'holidaybar\').remove()</script>\n')
s = s.replace(anchor, BAR + anchor, 1)
CSS = ('.holidaybar{background:#0A5A33;color:#fff;text-align:center;padding:9px 14px;font-size:14px;line-height:1.45}'
       '.holidaybar b{color:#FFE14F}.holidaybar em{font-style:normal;font-weight:700;color:#FFE14F}'
       '@media(max-width:700px){.holidaybar{font-size:12.5px;padding:7px 10px}.holidaybar span{display:block}}\n')
i = s.index('.salebar{')
s = s[:i] + CSS + s[i:]
open(P, 'w', encoding='utf-8').write(s)
print('holiday notice added')
