# Makkie Wholesalers — working rules

## Links in customer replies
- Never send a makkies.co.za link that has not been checked. Before giving any WhatsApp reply that contains links,
  run `marketing/website/check-links.sh "<the reply text>"` and fix every link it marks BROKEN.
- Never write a made-up or placeholder link (e.g. `https://makkies.co.za/p/...`). Look up the real slug first.
- Category pages are `/c/<slug>/` and only these exist: see the folders in the site's `public/c/` (e.g. tribal-blankets-basotho,
  tribal-blankets-xhosa, tribal-blankets-ndebele, mink-blankets, shawls-and-throws-100-acrylic, kangas, scarves,
  czech-glass-seed-beads). There is no /c/tribal-blankets/ or /c/shawls-throws/.

## Courier quotes
- The site's courier-quote API does not include outlying-area surcharges. For small or rural towns (not cities or suburbs),
  add R60 to the quote before giving the customer a delivery price. Example: Sterkspruit was quoted R156 and actually cost R209.
