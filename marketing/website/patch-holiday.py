# Festive dispatch notice (Dec 2026):
#  1. a green banner on the home page, just above the round category pictures;
#  2. a pop-up at checkout, shown before the customer pays by card, gets bank details or sends the order on WhatsApp.
# Both hide themselves from 11 Jan 2027, when dispatch reopens.
# Usage: python3 patch-holiday.py public/index.html   (safe to run again: replaces an older version of the notice)
import re, sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()

# remove any earlier version
s = re.sub(r'<div class="holidaybar" id="holidaybar">.*?</script>\n', '', s, flags=re.S)
s = re.sub(r'\.holidaybar\{.*?\n', '', s)
s = re.sub(r'<script id="holidaypop">.*?</script>\n', '', s, flags=re.S)

END = '2027-01-11T00:00:00+02:00'
MSG = ('Orders placed after <em>23 December 2026</em> will only be sent out after <em>11 January 2027</em>, '
       'as our dispatch is closed over the festive period.')

anchor = '<div class="hg-w"><div class="hg-chips" id="hgChips"></div></div>'
if anchor not in s:
    raise SystemExit('category circles not found')
BAR = ('<div class="holidaybar" id="holidaybar">\U0001F384 <b>Festive break:</b> <span>' + MSG + ' \U0001F64F\U0001F3FD</span></div>'
       '<script>if(Date.now()>=Date.parse("' + END + '"))document.getElementById(\'holidaybar\').remove()</script>\n')
s = s.replace(anchor, BAR + anchor, 1)

CSS = ('.holidaybar{background:#0A5A33;color:#fff;text-align:center;padding:12px 16px;font-size:15px;line-height:1.5;border-radius:10px;max-width:1200px;margin:16px auto 0}'
       '.holidaybar b{color:#FFE14F}.holidaybar em{font-style:normal;font-weight:700;color:#FFE14F}'
       '.hpop{position:fixed;inset:0;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;z-index:9999;padding:16px}'
       '.hpop>div{background:#fff;border-radius:14px;max-width:440px;width:100%;padding:24px 22px;text-align:center;box-shadow:0 10px 40px rgba(0,0,0,.3)}'
       '.hpop h3{margin:0 0 10px;color:#0A5A33;font-size:20px}.hpop p{margin:0 0 18px;font-size:15px;line-height:1.55;color:#222}'
       '.hpop em{font-style:normal;font-weight:700;color:#0A5A33}'
       '.hpop button{display:block;width:100%;padding:12px;border-radius:8px;font-size:15px;font-weight:700;cursor:pointer;margin-top:8px}'
       '.hpop .ok{background:#0A5A33;color:#fff;border:0}.hpop .no{background:#fff;color:#333;border:1px solid #ccc}'
       '@media(max-width:700px){.holidaybar{font-size:13.5px;padding:10px 12px;margin:12px 12px 0}.holidaybar span{display:block}}\n')
i = s.index('.salebar{')
s = s[:i] + CSS + s[i:]

POP = ('<script id="holidaypop">(function(){if(Date.now()>=Date.parse("' + END + '"))return;'
       'var orig=placeOrder,ok=false;'
       'placeOrder=function(e){if(ok){ok=false;return orig.apply(this,arguments);}'
       'e.preventDefault();var f=e.target;if(!f.reportValidity())return;'
       'var d=document.createElement("div");d.className="hpop";'
       'd.innerHTML=\'<div role="dialog" aria-modal="true"><h3>\U0001F384 Festive break</h3><p>' + MSG + '</p>'
       '<button class="ok" type="button">I understand, continue</button><button class="no" type="button">Go back</button></div>\';'
       'document.body.appendChild(d);'
       'd.querySelector(".no").onclick=function(){d.remove();};'
       'd.querySelector(".ok").onclick=function(){d.remove();ok=true;placeOrder({preventDefault:function(){},target:f});};'
       '};})();</script>\n')
i = s.rindex('</body>')
s = s[:i] + POP + s[i:]

open(P, 'w', encoding='utf-8').write(s)
print('holiday notice + checkout pop-up added')
