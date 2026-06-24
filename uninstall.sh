#!/usr/bin/env bash
#
# SilkDash uninstaller for Pwnagotchi
#
#   curl -sSL https://raw.githubusercontent.com/AloreBB/silkdash-pwnagotchi/main/uninstall.sh | sudo bash
#
set -euo pipefail

PLUGIN_FILE="/usr/local/share/pwnagotchi/custom-plugins/silkdash.py"
CONFIG_FILE="/etc/pwnagotchi/config.toml"
BEGIN_MARKER="# >>> silkdash >>>"
END_MARKER="# <<< silkdash <<<"

if [ -t 1 ]; then
  C='\033[36m'; G='\033[32m'; Y='\033[33m'; B='\033[1m'; D='\033[2m'; N='\033[0m'
else
  C=''; G=''; Y=''; B=''; D=''; N=''
fi
info() { printf "${C}›${N} %s\n" "$1"; }
ok()   { printf "${G}✓${N} %s\n" "$1"; }
die()  { printf "${R:-}${N}✗ %s\n" "$1" >&2; exit 1; }

printf "\n${B}${C}▌ Uninstall SilkDash${N}\n\n"

[ "$(id -u)" -eq 0 ] || die "Needs root. Re-run with: sudo bash uninstall.sh"

# 1. remove the plugin file
rm -f "$PLUGIN_FILE"
ok "Removed $PLUGIN_FILE"

# 2. clean config.toml (marker block OR plain section header)
if [ -f "$CONFIG_FILE" ]; then
  if grep -q "$BEGIN_MARKER\|\[main\.plugins\.silkdash\]" "$CONFIG_FILE"; then
    info "Cleaning config.toml..."
    awk -v b="$BEGIN_MARKER" -v e="$END_MARKER" '
      $0==b {f=1; next}
      $0==e {f=0; next}
      f {next}
      /^\[main\.plugins\.silkdash\]/ {skip=1; next}
      skip && /^\[/ {skip=0}
      skip {next}
      {print}
    ' "$CONFIG_FILE" > "$CONFIG_FILE.tmp" && mv "$CONFIG_FILE.tmp" "$CONFIG_FILE"
    ok "Config cleaned."
  fi
fi

# 3. restart
info "Restarting pwnagotchi..."
systemctl restart pwnagotchi 2>/dev/null || true

echo ""
printf "${G}${B}✓ SilkDash uninstalled.${N}\n\n"
