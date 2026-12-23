# Upload status

LIVE since 23 Dec 2026 (deploy 6b2bcc2aeceb6da85a305d47): oval necklaces (PBN-, all 21 colours) sold out (patch-soldout.py); free gift is now blanket pins only, ticked automatically (patch-gift.py).
LIVE since 23 Dec 2026 (deploy 6b2bc00fe8468379f6be4c65): wording "sent out after 11 January 2027". Previously LIVE since 23 Dec 2026 (deploy 6b2bbe97505e82664a15599d): festive notice says orders after 23 December are sent on 11 January, plus a pop-up at checkout before paying (card, EFT or WhatsApp). Previously LIVE since 22 Dec 2026 (deploy 6b2a9bc9b6c545a99f95d371): festive closing notice on the home page just above the round category pictures (patch-holiday.py): closed 30 Dec - back 11 Jan, order by 29 Dec. Hides itself on 11 Jan 2027.

WAITING: Google tag GTM-KK4T2JZF (Google Ads account 475-869-5333) on all pages + add_to_cart/begin_checkout/purchase events (patch-gtag.py), privacy notice line. LIVE since 19 Nov 2026 (deploy 6afeacff76728373e4262552).


LIVE: Czech seed bead feed images (feed-img/, square, Google only) + Plaid Throw (SHW-014) photos restored (images/*.JPG uppercase, from the supplier). LIVE since 19 Nov 2026 (deploy 6afeb8b990b64b001e77b8f3).
LIVE: Black Friday landing page /black-friday/ (make-seo-pages.py, only while SALE is on) + "See all deals" link in the sale banner. LIVE since 19 Nov 2026 (deploy 6afeb18eed6cccc962def814). Request indexing in Search Console. Removed automatically by the Dec 1 rebuild (then 302 to /).

LIVE since 14 Dec 2026 (deploy 6b2001ef88bea56a0b8d1966): Cloudsoft Shawls (GSH-001..007) and Plain Chenille Throws (CSH-*, 14 colours) BACK on the site. HIDE_PREFIXES emptied, TEMPORARY 302 block removed from _redirects, chat assistant points at the plain chenille again. The live page no longer had them, so they were rebuilt from category-ads-source/ads.json + instagram/source/ph photos (one square photo each, R175).
(Hidden 18 Nov 2026, deploy 6afd80713929aec8a9d2dd3a.)

LIVE since 19 Nov 2026 (deploy 6afebe3bac22755e116a1589): basket fixes (patch-basket.py): drawer scrolls as one with Checkout always on screen, quantity -/+ and Remove on the checkout summary, narrow phones no longer side-scroll.

LIVE since 19 Nov 2026 (deploy 6afecbd6cc5ee5e8fe7e779d): shop grid photos (patch-images.py): first 8 load straight away, failed photos retried once (customer from TikTok saw grey boxes on Mirrors).

LIVE since 19 Nov 2026 (deploy 6afed3e4806d8932d241decf): PAXI allowed for mirrors + real mirror weights (patch-paxi.py).

LIVE since 19 Nov 2026 (deploy 6afed9967e3be68d42355d39): big Black Friday section on the home page (patch-bfhome.py, white, the 4 home blankets): heading, free gift, countdown, 4 deals, Shop all deals.

LIVE since 19 Nov 2026 (deploy 6afedef20d9667e9e2b431a0): 'Shop all deals' / 'See all deals' open the shop with all sale items grouped (Shawls, Blankets, Beads, rest) + jump buttons (patch-bfhome.py); /black-friday/ button goes there too (make-seo-pages.py).

LIVE since 21 Nov 2026 (deploy 6b0152ac6ddd826ae01069f6): WebSite structured data on the home page so Google shows 'Makkie Wholesalers' above results (patch-sitename.py).

LIVE since 22 Nov 2026 (deploy 6b03611da079c05879134b18): Google feed: 'Tobacco'->'Tan', 'Champagne'->'Pale Beige' in feed titles, Smoking Pipes left out (make-seo-pages.py) - Merchant Center tobacco/alcohol policy flags.

LIVE since 22 Nov 2026 (deploy 6b03611da079c05879134b18): card sales counted after PayFast return (patch-paidflag.py + track/t.js): Google Ads purchase conversion + stats 'order' were never sent because the page cleared #paid first.

LIVE since 23 Nov 2026 (deploy 6b043164c213f11a9b9028a6): CZ-46112 8/0 loose real pack photo (patch-czphotos.py); phone product pop-up photo no longer squashed (patch-modalpic.py); patch-sitename.py now inserts right after <head> (it had pushed later CSS patches into the invoice template).

LIVE since 23 Nov 2026 (deploy 6b0452f78640106ad58ec661): back in stock (patch-soldout.py): CZ-53250 Opaque Bright Green loose 3/0, 5/0, 8/0.

LIVE since 25 Nov 2026 (deploy 6b06a48fb33a5d4a3e8a3e10): PAXI big bag (R125) whenever a blanket is in the basket (patch-paxi.py); mink blankets still off PAXI.

LIVE since 27 Nov 2026: Matlama Black/Scarlet + Maroon/Light Grey sold out (patch-soldout.py).

SCHEDULED 1 DEC 2026 00:10 (trigger trig_01WqmyzM4PoHnHfajZPVga8d): run make-seo-pages.py public in the deploy folder (sale drops itself after the end date; home title/description sale wording now removed too) and upload. The shop's own sale code (banner, prices, gift, home section, deals) switches off by itself at midnight.
Later full rebuilds: keep patch-promo.py + patch-gift.py + patch-offers.py (free gift over R1,000 continues after the sale; the sale part switches itself off by date); patch-bfhome.py is harmless (hides itself after the sale) but can be left out.

WAITING (in the deploy folder, goes up with the 1 Dec upload): free gift over R1,000 continues after Black Friday; top bar shows 'Free gift on orders over R1,000' (patch-offers.py). so Google pages and feed show normal prices.

Before that: 14 Dec 2026 (deploy 6b1f87ab76819119a0fe8868): Matlama Black/Light Grey sold out, Black/Scarlet back in stock; Cerise Pink (CH-5009) back in stock (patch-soldout.py). Earlier try on 11 and 13 Dec was skipped by Netlify (account credit usage exceeded).
Last upload: 18 Nov 2026 (deploy 6afd8a1933f212664ab55726): gift box layout fix on laptops.
Before that: 7 Dec 2026 (deploy 6b16c76850faf5f826602b6e): Plastic 2 Pipe Ndebele Whistle (WHS-001) sold out (patch-soldout.py).
Before that: 7 Dec 2026 (deploy 6b165170d8e4fae7d21ad7b9): basket note says "Courier from R150" instead of the basket weight (patch-basket-courier.py, after the checkout patches).
Before that: 6 Dec 2026 (deploy 6b157d7e58abb6bad9c5db43): shop collection only for steeltrunks (patch-collect-trunks.py, after the checkout patches).
Before that: 6 Dec 2026 (deploy 6b152624f453447f09ffc82a): 1 blanket per big PAXI bag (patch-paxi-blankets.py).
Before that: 4 Dec 2026 (deploy 6b125aef68eb91d8d051bb2a): courier for mink blankets priced as separate parcels on one waybill (patch-courier-parcels.py after patch-livecourier.py; courier-quote.mjs takes parcels[]).
Before that: 3 Dec 2026 (deploy 6b118f3710d673ebf14d59ff): card orders send the orders form + NEW ORDER email before PayFast (patch-cardorder-email.py).
Before that: 3 Dec 2026 (deploy 6b1144803a5f472bb77ca27b): max 2 blankets per big PAXI bag (patch-paxi-blankets.py, after patch-delivery-prices.py on rebuilds).
Before that: 3 Dec 2026 (deploy 6b11434188984d1ebb0dad4b): Moholobela R625.
Before that: 3 Dec 2026 (deploy 6b11281324f94b2c44cdbc27): Seannamarena (TRB-011) sold out; church sticks 60cm+ off PAXI (patch-paxi-long.py, run after patch-paxi.py on rebuilds).
Before that: 2 Dec 2026 (deploy 6b101d8b81cf61fd4de49cdb): flag whistles removed as a free-gift option (patch-gift.py).
Before that: 1 Dec 2026 (deploy 6b0ea62f8e35d8c4222e666a): order number retries the counter 4 times before the MK backup (patch-ordernoretry.py), OK Pocket Knife ships at 100g. Later rebuilds: run patch-ordernoretry.py too.
Before that: 1 Dec 2026 00:10 (deploy 6b0df4b9a4caada24e557737): Black Friday ended (make-seo-pages: normal prices, no sale_price, title without Black Friday), patch-delivery-prices --band1 (PAXI R75/R140, courier from R150), Czech 47112 and 33070 8/0 loose sold out, free gift over R1,000 continues.
Before that: 30 Nov 2026 (deploy 6b0da9546450869582689c97): live Courier Guy price at checkout (/api/courier-quote, key in Netlify env TCG_API_KEY, api.portal.thecourierguy.co.za, +10%, never below COURIER_MIN); patch-delivery-prices.py in (PAXI R75/R140 + courier min R150 switch on by date 1 Dec). Later rebuilds: run patch-delivery-prices.py and patch-livecourier.py after patch-paxi.py.
Before that: 30 Nov 2026 (deploy 6b0d40364c4e3ec631eb6a3b): Czech 46112 sold out (loose too); patch-offers in (no visible change until the sale ends). End-of-sale upload still due 1 Dec 00:10.
Before that: 17 Nov 2026 (deploy 6afc716a934ea492532a1f1f): free gift choice with photos (patch-gift.py), clearer sale totals, sale prices on Google pages/feed/llms.txt.
Before that: 17 Nov 2026 (deploy 6afc6ad966932895503e4b29): BLACK FRIDAY SALE (patch-promo.py): 7% off (5% on SHW-002, TRB-005,
MNK-003, MNK-005, CHS-001; none on steeltrunks, brass bells, 100m ziela), crossed-out prices + Save, free gift over R1,000, banner.
Switches itself off 1 Dec 2026 00:00 SA time. Remove patch-promo.py from the build after that.
Before that: 16 Nov 2026 (deploy 6afb1123869fd1f72b295255): visitor tracking (patch-track.py, track.mjs + stats.mjs, private page /stats/#KEY).
Before that: Last upload: 16 Nov 2026 (deploy 6afb0e7da8018e923d2e0260): product pop-up fits the visible phone screen (buttons reachable).
Before that: 16 Nov 2026 (deploy 6afaf0b8928f421ce3c7783d): hover zoom on home circles and main photos.
Before that: 16 Nov 2026 (deploy 6afaefb895be0e10e963176c): home main picture is 4 blankets (Umbhalo, Khotso,
Xhosa black stripe, Elizabeth Basotho blue); laptop: sub-categories and home circles wrap (all visible).
Before that: 16 Nov 2026 (deploy 6afac2f937419ac4b9d32cc0): new home page (Look G, patch-home.py + home-g/ photos),
easier navigation (patch-nav.py: menu with photos, search suggestions, breadcrumbs, load more); Czech beads 28020/98140/13600/98170/
58410 loose back, 46112 loose R135 added, 98190 removed; Block Bath Towel (TWL-003) sold out.
Last upload: 31 Oct 2026 (deploy 6ae5b82b09fec2e4bff0b780): PayFast card payments back on (card: true).

Nothing waiting. Last upload: 26 Oct 2026 (deploy 6adf4a37131486d9c88d90a2): Swazi Necklace TRD-035 (R150), Pedi Necklace TRD-036 (R70),
Star Beads ABT-003 (R170); category renamed Alphabet, Teething & Star Beads (old /c/ address redirects).
Before that: Last upload: 26 Oct 2026 (deploy 6adf23f93865a068e2f5b141): breadcrumb fix, brand and return policy in product data.
Before that: Last upload: 24 Oct 2026 (deploy 6adca5ae9955e6ef79dba0c0): /returns/, /terms/ and /privacy/ pages.
Before that: Last upload: 24 Oct 2026 (deploy 6adc790da89fab7ca23aa4c4): Google Search Console file google406f92a996be65c6.html.
Before that: 24 Oct 2026 (deploy 6adc707991f65af146be491a): Ndebele Beaded Hat back in stock;
search-engine pages (589 product pages, 62 category pages, /products/, sitemap.xml, robots.txt, google-products.xml, llms.txt).
Done 24 Oct 2026: makkies.co.za verified in Google Search Console (HTML file) and sitemap.xml submitted; Bing Webmaster Tools set up.
To do: add https://makkies.co.za/google-products.xml in Google Merchant Center (daily fetch).

Before that: 21 Oct 2026: Block Bath Towel R95, thick matseka R25, new Goleet Rings (R250).
Before that: 20 Oct 2026: Mapoto Canvas Apron moved to Traditional Ndebele Accessories.
Before that: 20 Oct 2026: Beaded Knob Stick and both wooden axes moved to Traditional Ndebele Accessories.
Before that: 20 Oct 2026 (deploy 6ad76f2f6e05d5a0dcc32d3b): Brooches and Beaded Accessories as their own
categories under Clothing & Traditional Wear.
Before that: 20 Oct 2026 (deploy 6ad76dd86dd95d71a8d8d374): axe colour names, flipped Mapoto photo, shell belt
and necklace sizes, matseka items to Bangles, new Dimit Coins / Beaded Accessories / Shells categories under Beads, axes to
Scissors, Knives & Axes, Haberdashery · Brooches.
Before that: 20 Oct 2026 (deploy 6ad764fa39bc0f176a6d826a): Traditional Items category (33 products),
animal print berets, Colibri towels in 3 colours, bangles single/6-pack, whistle sizes swapped, Plain Berets with ZCC first.
Before that: 20 Oct 2026 — 17 new products, 7 replacement photos, Beverly removed, catalogue edits
(splits, names, sizes, photo order). See README.md for how to rebuild and upload; the patch order is in the README / below:

patch-payfast.py, patch-checkout.py, patch-price-changes.py, patch-prices.py, patch-soldout.py, patch-shawlphotos.py,
patch-chenille.py, patch-shipping.py, patch-courier-rates.py, patch-remove-products.py,
`patch-new-products.py <index> new-products`, patch-catalogue-edits.py, patch-prices.py,
then patch-home.py, patch-nav.py, patch-track.py, patch-gtag.py, patch-promo.py + patch-gift.py + patch-bfhome.py (Black Friday only, until 30 Nov 2026; make-seo-pages.py then shows sale prices to Google. RE-UPLOAD ON 1 DEC without them so Google pages show normal prices), then patch-basket.py, patch-images.py, patch-paxi.py, patch-sitename.py, patch-paidflag.py, patch-modalpic.py and patch-offers.py (always; patch-offers needs patch-promo + patch-gift, which now stay in for the ongoing free gift, after patch-gift if used), then download photos (all images/ and thumbs/ the page uses), then patch-czphotos.py (real Czech pack photos, needs images/ + thumbs/),
then `make-shawl-thumbs.py public`, then `make-seo-pages.py public`.
