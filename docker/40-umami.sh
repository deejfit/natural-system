#!/bin/sh
# Rewrite the public analytics config from the container environment.
# UMAMI_WEBSITE_ID is the Umami website UUID. UMAMI_SCRIPT_SRC overrides the tracker URL.
set -eu

CONFIG="${UMAMI_CONFIG_PATH:-/usr/share/nginx/html/assets/analytics-config.js}"
DEFAULT_SRC="https://analytics.risingstep.com/script.js"
SRC=$(printf '%s' "${UMAMI_SCRIPT_SRC:-$DEFAULT_SRC}" | tr -d '[:space:]')
ID=$(printf '%s' "${UMAMI_WEBSITE_ID:-}" | tr -d '[:space:]')

if ! printf '%s' "$SRC" | grep -Eq '^https://[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9._~/-]*\.js$'; then
  echo "umami: UMAMI_SCRIPT_SRC must be an https URL ending in .js" >&2
  exit 1
fi

if [ -n "$ID" ] && ! printf '%s' "$ID" | grep -Eq '^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'; then
  echo "umami: UMAMI_WEBSITE_ID must be a UUID" >&2
  exit 1
fi

if [ -z "$ID" ]; then
  echo "umami: UMAMI_WEBSITE_ID is unset; the tracker will not load" >&2
fi

mkdir -p "$(dirname "$CONFIG")"
tmp="${CONFIG}.tmp"
cat > "$tmp" <<EOF
window.NATURAL_SYSTEM_UMAMI = {
  scriptSrc: "${SRC}",
  websiteId: "${ID}"
};
EOF
mv "$tmp" "$CONFIG"
