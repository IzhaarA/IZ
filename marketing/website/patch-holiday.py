# Festive closing notice on the home page, just above the round category pictures (Dec 2026).
# Shows until we reopen on 11 Jan 2027, then hides itself.
# Usage: python3 patch-holiday.py public/index.html
import sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'id="holidaybar"' in s:
    print('holiday notice already patched'); sys.exit()
anchor = '<div class="hg-w"><div class="hg-chips" id="hgChips"></div></div>'
if anchor not in s:
    raise SystemExit('category circles not found')
BAR = ('<div class="holidaybar" id="holidaybar">\U0001F384 <b>Festive break:</b> we\'re closed from 30 December and back on 11 January. '
       '<span>Order by <em>23 December</em> and we\'ll send your parcel before we close \U0001F64F\U0001F3FD</span></div>'
       '<script>if(Date.now()>=Date.parse("2027-01-11T00:00:00+02:00"))document.getElementById(\'holidaybar\').remove()</script>\n')
s = s.replace(anchor, BAR + anchor, 1)
CSS = ('.holidaybar{background:#0A5A33;color:#fff;text-align:center;padding:12px 16px;font-size:15px;line-height:1.5;border-radius:10px;max-width:1200px;margin:16px auto 0}'
       '.holidaybar b{color:#FFE14F}.holidaybar em{font-style:normal;font-weight:700;color:#FFE14F}'
       '@media(max-width:700px){.holidaybar{font-size:13.5px;padding:10px 12px;margin:12px 12px 0}.holidaybar span{display:block}}\n')
i = s.index('.salebar{')
s = s[:i] + CSS + s[i:]
open(P, 'w', encoding='utf-8').write(s)
print('holiday notice added')
