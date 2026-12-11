// Makes a PDF + PNG invoice in the website's invoice style.
// Usage: node make-invoice.cjs <site index.html> <order.json>   (writes ../invoices/Invoice-<no>.pdf/.png)
// order.json: {no (leave out to take the next number from the website), date, name, cell, email, mode: 'paxi'|'collect'|'courier', addr, delivery (optional rand), items: [[option code, qty], ...],
//              paid (optional: true for EFT, or how it was paid, e.g. "card")}
// Quotation (optional "unitText" replaces the pack size wording): add "quote": "Q-MWO-1234" (does not use an order number), optional "billTo": [lines], "valid": days, "note",
//            mode "none" (no delivery row), and a special price as a third item value: [code, qty, price].
// Items not on the website: {"n": name, "c": grey line, "l": detail, "qty": 30, "price": 230}.
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path');
const O = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
// No "no" in the order file: take the next number from the website's counter (/api/next-order, the same one website
// orders use, so numbers never clash) and save it into the order file, so running this again keeps the same number.
if (O.quote) O.no = O.quote;
// Guard against number clashes (10 Dec 2026: a hand-typed MWO-0076 clashed with a website order).
// 1) A typed number must already have come from the website counter (not above its last number).
// 2) A number belongs to one customer only: the ledger invoices/numbers.json remembers who has each number.
if (O.no && !O.quote) {
  const last = JSON.parse(require('child_process').execFileSync('curl', ['-sSf', '-m', '30', 'https://makkies.co.za/api/next-order'], { encoding: 'utf8' })).last;
  if (+O.no.slice(4) > +last.slice(4)) throw new Error(`${O.no} has not been handed out by the website yet (last is ${last}). Leave "no" out of the order file so the next free number is taken.`);
}
const LEDGER = path.join(__dirname, '..', 'invoices', 'numbers.json');
const ledger = fs.existsSync(LEDGER) ? JSON.parse(fs.readFileSync(LEDGER, 'utf8')) : {};
const checkLedger = () => { if (O.quote) return;
  if (ledger[O.no] && ledger[O.no] !== O.name) throw new Error(`${O.no} already belongs to ${ledger[O.no]}. Leave "no" out to take a new number.`);
  ledger[O.no] = O.name; fs.writeFileSync(LEDGER, JSON.stringify(ledger, null, 1)); };
if (O.no) checkLedger();
if (!O.no) {
  const r = JSON.parse(require('child_process').execFileSync('curl', ['-sSf', '-m', '30', '-X', 'POST', 'https://makkies.co.za/api/next-order'], { encoding: 'utf8' }));
  if (!/^MWO-\d{4,}$/.test(r.no || '')) throw new Error('no order number from the website: ' + JSON.stringify(r));
  O.no = r.no; fs.writeFileSync(process.argv[3], JSON.stringify(O, null, 1)); checkLedger();
}
const FONTCSS = "@font-face {\n  font-family: 'DM Serif Display';\n  font-style: italic;\n  font-weight: 400;\n  font-display: swap;\n  src: url(FONTDIR/f1.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}\n@font-face {\n  font-family: 'DM Serif Display';\n  font-style: normal;\n  font-weight: 400;\n  font-display: swap;\n  src: url(FONTDIR/f3.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}\n@font-face {\n  font-family: 'Source Sans 3';\n  font-style: normal;\n  font-weight: 400;\n  font-display: swap;\n  src: url(FONTDIR/f10.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}\n@font-face {\n  font-family: 'Source Sans 3';\n  font-style: normal;\n  font-weight: 700;\n  font-display: swap;\n  src: url(FONTDIR/f17.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}\n@font-face {\n  font-family: 'Source Sans 3';\n  font-style: normal;\n  font-weight: 900;\n  font-display: swap;\n  src: url(FONTDIR/f24.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}\n@font-face {\n  font-family: 'Space Mono';\n  font-style: normal;\n  font-weight: 700;\n  font-display: swap;\n  src: url(FONTDIR/f27.woff2) format('woff2');\n  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n}".split('FONTDIR/').join('file://' + __dirname + '/fonts/');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.route('**/*', r => r.request().url().startsWith('file://') ? r.continue() : r.abort());
  await p.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(800);
  const info = await p.evaluate(([FONTCSS, O]) => {
    // an item is [option code, qty, price?] for website products, or {n, c, l, qty, price} for things not on the website
    const ls = O.items.map(it => { if (!Array.isArray(it)) return { free: it, qty: it.qty, total: it.price * it.qty };
      const [vid, q, price] = it; const p = PRODUCTS.find(x => x.variants.some(v => v.id === vid)), v = p.variants.find(x => x.id === vid); return { p, v, qty: q, total: (price ?? v.price) * q }; });
    const sub = ls.reduce((a, l) => a + l.total, 0), sh = O.mode === 'collect' ? 0 : (O.delivery ?? (O.mode === 'paxi' ? paxiBags(ls.filter(l => !l.free)).cost : null)), tot = sub + (sh || 0);
    const so = { no: O.no, date: O.date, first: O.name, last: '', cell: O.cell || '', email: O.email || '', addr: O.addr, mode: O.mode, pay: 'eft',
      bags: O.mode === 'paxi' ? paxiBags(ls.filter(l => !l.free)).bags : 1,
      lines: ls.map(l => l.free ? ({ n: l.free.n, c: l.free.c || '', l: l.free.l || '', q: l.qty, t: l.total }) : ({ n: fullName(l.p), c: l.p.category + ' · ' + (l.p.code && /^Shawls & Throws/.test(l.p.category) ? 'Code ' + l.p.code + ' · ' : '') + l.v.id, l: vdetail(l.p, l.v) + ((O.quote || O.unitText) && (O.unitText || (l.p.unit && l.p.unit !== 'unit')) ? ' · ' + (O.unitText || l.p.unit) : ''), q: l.qty, t: l.total })), sub, sh, tot };
    const css = [...document.querySelectorAll('style')].map(s => s.textContent).join('\n');
    let html = invoiceHTML(so, !!O.paid);
    if (O.paid) html = html.replace(/<div class="ipay">[\s\S]*?<\/div><\/div>|<div class="ipay">[\s\S]*?<\/p><\/div>/,     // paid: no bank details, just a thank-you line
      `<div class="ipay"><h4>Payment</h4><p><b>Paid in full by ${O.paid === true ? 'EFT' : O.paid}</b> into our FNB account. Reference ${so.no}. Thank you.</p></div>`);
    if (!O.quote) {                      // invoice: optional billTo lines, no delivery row (mode "none"), extra note in the footer
      if (O.billTo) html = html.replace(/(<h4>Billed to<\/h4>)[\s\S]*?(<\/div>)/, `$1${O.billTo.map((x, i) => i ? x : '<b>' + x + '</b>').join('<br>')}${O.cell ? '<br>Cell ' + O.cell : ''}$2`);
      if (O.mode === 'none') html = html.replace(/<div class="ibox"><h4>(Collection|PAXI point|Deliver to)<\/h4>[\s\S]*?<\/div>/, '')
        .replace(/<tr><td class="it">Delivery[\s\S]*?<\/tr>/, '').replace(/(<div class="ifoot">All prices include 15% VAT\. )[^G]*/, '$1');
      if (O.note) html = html.replace(/(<div class="ifoot">All prices include 15% VAT\. )/, `$1${O.note} `);
    }
    if (O.quote) {                       // quotation: same look, quote wording, no delivery unless asked, bank details kept
      html = html.replace(/>Invoice /, '>Quotation ').replace('>INVOICE<', '>QUOTATION<')
        .replace(/<div class="istatus[^"]*">[^<]*<\/div>/, `<div class="istatus">VALID FOR ${O.valid || 14} DAYS</div>`)
        .replace('<h4>Billed to</h4>', '<h4>Quotation for</h4>').replace('Thank you for your order', 'Thank you for considering us').replace(/>Total due</, '>Total<');
      if (O.billTo) html = html.replace(/(<h4>Quotation for<\/h4>)[\s\S]*?(<\/div>)/, `$1${O.billTo.map((x, i) => i ? x : '<b>' + x + '</b>').join('<br>')}${O.cell ? '<br>Cell ' + O.cell : ''}$2`);
      if (O.mode === 'none') html = html.replace(/<div class="ibox"><h4>(Collection|PAXI point|Deliver to)<\/h4>[\s\S]*?<\/div>/, '')
        .replace(/<tr><td class="it">Delivery[\s\S]*?<\/tr>/, '');
      html = html.replace(/<div class="ifoot">[\s\S]*?<\/div>/, `<div class="ifoot">All prices include 15% VAT. This quotation is valid for ${O.valid || 14} days from the date above and is subject to stock availability. ${O.note || ''} To accept, reply on WhatsApp or pay using the reference ${so.no}.</div>`);
    }
    document.documentElement.innerHTML = `<head><meta charset="utf-8"><style>${FONTCSS}
${css}
      body{background:#fff;margin:0;padding:18px;font-family:'Source Sans 3',Segoe UI,Helvetica,Arial,sans-serif}
      .invoice{border:0;margin:0 auto;max-width:820px} .noprint{display:none!important}
      /* saves ink: table headings without the black bar */
      .invoice thead,.invoice thead tr,.invoice th{background:transparent!important;color:#1f1a17!important} .invoice th{border-bottom:1.5px solid #1f1a17!important}
      ${O.ink === 'low' ? `/* ink saver: white page, thin grey lines, black text, logo in greyscale */
      .invoice *,.invoice *::before,.invoice *::after{background:transparent!important;box-shadow:none!important}
      .invoice::before,.invoice::after{display:none!important} .invoice{border-top:0!important;background:#fff!important}
      .invoice *{color:#000!important;border-color:#bbb!important}
      .invoice img,.invoice svg{filter:grayscale(1)}
      .invoice th{border-bottom:1.5px solid #000!important}
      .invoice [class*=box],.invoice .ipay{border:1px solid #bbb!important}
      .invoice [class*=status]{border:1px solid #000!important}` : ''}</style></head><body>${html}</body>`;
    return { no: so.no, tot, lines: so.lines.map(l => l.n + ' | ' + l.l + ' x' + l.q + ' = ' + l.t) };
  }, [FONTCSS, O]);

  console.log(JSON.stringify(info));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  const out = path.join(__dirname, '..', 'invoices', (O.quote ? 'Quote-' : 'Invoice-') + info.no + (O.inkSample ? '-lowink' : ''));
  // always one A4 page: long invoices are scaled down to fit (A4 printable height at 96dpi with these margins is about 1032px)
  const pageW = 794 - 2 * 37.8, pageH = 1123 - 2 * 45.4;
  const size = await p.evaluate(() => ({ w: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight }));
  const scale = Math.max(0.5, Math.min(1, pageW / size.w, pageH / size.h));
  await p.pdf({ path: out + '.pdf', format: 'A4', printBackground: true, scale, pageRanges: '1', margin: { top: '12mm', bottom: '12mm', left: '10mm', right: '10mm' } });
  await p.screenshot({ path: out + '.png', fullPage: true });
  await b.close();
})();
