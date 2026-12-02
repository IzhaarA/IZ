"""Three TikTok videos for December 2026 (after Black Friday, normal prices, no audio, MW oval logo only).
  dec-under100   : "Everything under R100": ten small items, each with its price sticker
  dec-gifts      : "Festive gift guide": seven gifts unwrapped one by one, free gift over R1,000
  dec-tradition  : "One shop. Every tradition.": Basotho, Ndebele, Xhosa, church, beadwork, kangas
Usage: python3 make_dec.py <site public folder>  -> img/d_*.jpg + dec-*.html (from dec-*.src.html)
Then:  node render.cjs dec-<name> full ; ffmpeg (see README) -> ../makkies-dec-<name>-tiktok.mp4"""
import json, os, re, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); PUB = sys.argv[1]; PH = os.path.join(H, 'img')
s = open(os.path.join(PUB, 'index.html'), encoding='utf-8').read()
i = s.index('[', s.index('const PRODUCTS')); d = 0
for k in range(i, len(s)):
    d += {'[': 1, ']': -1}.get(s[k], 0)
    if d == 0: break
BY = {p['id']: p for p in json.loads(s[i:k + 1])}
SOLD = json.loads(re.search(r'const SOLD_OUT = (\[[^\]]*\])', s).group(1))
sold = lambda vid: any(vid.startswith(x) for x in SOLD)
R = lambda x: 'R{:,}'.format(int(round(x)))
def price(pid, vi=0):
    v = BY[pid]['variants'][vi]; assert not sold(v['id']), v['id'] + ' is sold out'; return v['price']
def lo(pred):   # cheapest in-stock price over products matching pred(product)
    return min(v['price'] for p in BY.values() if pred(p) for v in p['variants'] if v.get('price') and not sold(v['id']))
def pic(name, pid, vi=0, src=None):
    im = Image.open(src or os.path.join(PUB, BY[pid]['variants'][vi]['img'])).convert('RGB')
    im.save(os.path.join(PH, f'd_{name}.jpg'), quality=92); return f'd_{name}'
def it(pid, name, sub, photo, mode='cover', pos='50% 50%', vi=0, **kw):
    return dict(n=name, s=sub, now=R(price(pid, vi)), img=photo, mode=mode, pos=pos, **kw)
cat = lambda c: (lambda p: p['category'].startswith(c))

U100 = [it('KNG-005', 'KANGAS', '1.5M · MANY PRINTS', 't_kanga', 'contain'),
        it('TRD-004', 'COWRIE SHELLS', '100G PACKET', pic('cowrie', 'TRD-004'), 'contain'),
        it('WOL-002', 'WOOL', '100G BALL · 20 COLOURS', pic('wool', 'WOL-002'), 'contain'),
        it('NDJ-002', 'NDEBELE BRACELET', 'BEADED', pic('ndbr', 'NDJ-002'), 'contain'),
        it('CH-45B', 'GLASS SEED BEADS', 'CHINESE · 450G PACKET', pic('chred', 'CH-45B', 1), 'contain', vi=1),
        it('BEL-002', 'GOLD TEA BELL', 'SMALL 10CM', pic('bell', 'BEL-002'), 'contain'),
        it('PBN-E23', 'BEADED NECKLACE', 'OVAL BEADS · 21 COLOURS', 't_n_pbn-e23_c', 'contain'),
        it('WHS-006', '3 PIPE WHISTLE', 'METAL', pic('whistle', 'WHS-006'), 'contain'),
        it('BER-006', 'PLAIN BERET', '12" · MANY COLOURS', pic('beret_red', 'BER-006'), 'contain'),
        it('PSH-016', 'PLAIN SHAWL', '120X120CM · 29 COLOURS', 't_plain_red', 'cover', '50% 30%')]
assert all(int(x['now'][1:].replace(',', '')) < 100 for x in U100)
GIFTS = [it('MNK-014', 'PARIS MINK', '2 PLY · IN A GIFT BOX', 'um_mnk-014', who='For Mama'),
         it('TRB-010', 'KHOTSO', 'BASOTHO BLANKET', 'bs_trb-010', who='For Baba'),
         it('NDH-005', 'NDEBELE PAINTED HAT', 'HAND PAINTED', pic('ndhat', 'NDH-005'), 'contain', who='For the culture lover'),
         it('SHW-011', 'WHITE WEDDING SHAWL', '150X150CM', 't_wedding', pos='50% 30%', who='For the bride'),
         it('LMB-001', 'LAMBERET', '12" · 8 COLOURS', pic('lamb', 'LMB-001'), 'contain', who='For church'),
         it('TRB-022', 'ELIZABETH', 'BASOTHO BLANKET', 'pay_elizabeth', who='For Gogo'),
         it('TRB-029', 'XHOSA STRIPE BLANKET', '3 COLOURS', 'xh_stripe_01', who='For the home')]
FREE = [dict(n='10 blanket pins', img='t_g_pins'), dict(n='Beaded oval necklace', img='t_n_pbn-e29_c')]
TRAD = [dict(w='BASOTHO', s='Basotho blankets', fr=R(lo(cat('Tribal Blankets · Basotho'))), img='bs_trb-024', ins='bs_trb-020', col='#2A6FDB'),
        dict(w='NDEBELE', s='Blankets, hats & accessories', fr=R(lo(lambda p: 'Ndebele' in p['category'])), img='pay_umbhalo', ins='pay_ziela_gold', col='#F2B705'),
        dict(w='XHOSA', s='Xhosa blankets', fr=R(lo(cat('Tribal Blankets · Xhosa'))), img='xh_stripe_03', ins='xh_stripe_02', col='#E1251B'),
        dict(w='CHURCH', s='Berets, lamberets & more', fr=R(lo(cat('Berets'))), img=pic('lamb2', 'LMB-007'), ins='d_lamb', col='#118A4B'),
        dict(w='BEADWORK', s='Czech & Chinese seed beads', fr=R(lo(lambda p: 'Seed Beads' in p['category'])), img='cz_cz-63030', ins='pay_czech1', col='#00A3B4'),
        dict(w='KANGAS', s='1.5m prints', fr=R(lo(cat('Kangas'))), img='t_kanga', ins='kg_kng-014', col='#E0218A')]
CFG = {'under100': dict(P=U100), 'gifts': dict(P=GIFTS, G=FREE), 'tradition': dict(P=TRAD)}
for name, c in CFG.items():
    t = open(os.path.join(H, f'dec-{name}.src.html'), encoding='utf-8').read()
    open(os.path.join(H, f'dec-{name}.html'), 'w', encoding='utf-8').write(t.replace('/*CFG*/{}', json.dumps(c, ensure_ascii=False)))
    print(name, [(x.get('n') or x.get('w'), x.get('now') or x.get('fr')) for x in c['P']])
