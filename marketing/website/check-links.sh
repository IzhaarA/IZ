#!/bin/bash
# Checks makkies.co.za links before they go into a WhatsApp reply.
# Usage: marketing/website/check-links.sh <url or text containing urls> ...
# Prints OK or BROKEN for each link (checks the live site).
grep -oE 'https://makkies\.co\.za/[^ )"]*' <<<"$*" | sort -u | while read -r u; do
  c=$(curl -s -o /dev/null -w '%{http_code}' -L -m 20 "$u")
  [ "$c" = 200 ] && echo "OK      $u" || echo "BROKEN  $u ($c)"
done
