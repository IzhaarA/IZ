// Live courier price from The Courier Guy (Shiplogic rates API) + 10% markup, rounded up to the rand.
// POST {street, suburb, city, code, province?, kg, value?, parcels?: [kg, kg, ...]}  (parcels: one waybill, several parcels)  ->  {price, service, eta}  (price includes VAT)
// The API key lives in the Netlify environment variable TCG_API_KEY (secret), never in the page.
const SHOP = { type: "business", company: "Makkie Wholesalers", street_address: "Shop D4, Pretoria Oriental Complex, 7th Street",
  local_area: "Marabastad", city: "Pretoria", zone: "GP", country: "ZA", code: "0002" };
const MARKUP = 1.10;
const PROV = { "Gauteng": "GP", "Western Cape": "WC", "Eastern Cape": "EC", "KwaZulu-Natal": "KZN", "Free State": "FS", "Limpopo": "LP", "Mpumalanga": "MP", "North West": "NW", "Northern Cape": "NC" };

export default async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const key = process.env.TCG_API_KEY;
  if (!key) return Response.json({ error: "not configured" }, { status: 503 });
  let b; try { b = await req.json(); } catch { return Response.json({ error: "bad request" }, { status: 400 }); }
  const s = (v, n = 120) => String(v ?? "").trim().slice(0, n);
  const street = s(b.street), suburb = s(b.suburb), city = s(b.city), code = s(b.code, 10), kg = Math.min(200, Math.max(0.1, Number(b.kg) || 1));
  if (!street || !city || !/^\d{4}$/.test(code)) return Response.json({ error: "address incomplete" }, { status: 400 });
  // parcels: each a rough box whose size grows with its weight (so volumetric weight stays close to the real weight).
  // Several parcels go on ONE waybill (e.g. each blanket packed on its own). Without "parcels", one parcel of kg.
  const box = w => { w = Math.min(200, Math.max(0.1, Number(w) || 1)); const side = Math.round(Math.max(20, Math.min(60, 20 * Math.cbrt(w / 2))));
    return { submitted_length_cm: side, submitted_width_cm: side, submitted_height_cm: side, submitted_weight_kg: w }; };
  const list = Array.isArray(b.parcels) && b.parcels.length ? b.parcels.slice(0, 30) : [kg];
  const body = {
    collection_address: SHOP,
    delivery_address: { type: "residential", street_address: street, local_area: suburb || city, city, zone: PROV[s(b.province, 40)] || s(b.province, 40) || undefined, country: "ZA", code },
    parcels: list.map(box),
    declared_value: Math.max(0, Math.min(100000, Number(b.value) || 0)),
  };
  const tries = [   // keys made on portal.thecourierguy.co.za use api.portal.thecourierguy.co.za (Shiplogic, Bearer key)
    ["https://api.portal.thecourierguy.co.za/v2/rates", { "Content-Type": "application/json", Authorization: "Bearer " + key }],
    ["https://api.shiplogic.com/v2/rates", { "Content-Type": "application/json", Authorization: "Bearer " + key }],
  ];
  let r, j, used, fails = [];
  for (const [url, headers] of tries) {
    try {
      r = await fetch(url, { method: "POST", headers, body: JSON.stringify(body), signal: AbortSignal.timeout(12000) });
      const t = await r.text();
      try { j = JSON.parse(t); } catch { j = null; }
      if (r.ok && j && j.rates && j.rates.length) { used = url.split("?")[0]; break; }
      fails.push({ url: url.split("?")[0], status: r.status, detail: (j ? JSON.stringify(j) : t).slice(0, 300) });
    } catch (e) { fails.push({ url: url.split("?")[0], detail: String(e).slice(0, 200) }); }
  }
  if (!used) return Response.json({ error: "courier unavailable", status: fails.map(x => x.status) }, { status: 502 });
  const rates = (j && j.rates) || [];
  // cheapest service (normally Economy)
  const best = rates.filter(x => x && Number(x.rate) > 0).sort((a, b) => Number(a.rate) - Number(b.rate))[0];
  if (!best) return Response.json({ error: "no rate" }, { status: 502 });
  const sl = best.service_level || {};
  const out = { price: Math.ceil(Number(best.rate) * MARKUP - 1e-9), service: sl.name || sl.code || "Courier", eta: sl.delivery_date_to || null };
  return Response.json(out);
};

export const config = { path: "/api/courier-quote" };
