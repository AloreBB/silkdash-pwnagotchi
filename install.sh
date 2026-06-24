#!/usr/bin/env bash
#
# SilkDash installer — one-command setup for Pwnagotchi
#
#   curl -sSL https://raw.githubusercontent.com/AloreBB/silkdash-pwnagotchi/main/install.sh | sudo bash
#
# Or clone & run:
#   sudo bash install.sh
#
set -euo pipefail

PLUGIN_NAME="silkdash"
PLUGIN_DIR="/usr/local/share/pwnagotchi/custom-plugins"
CONFIG_FILE="/etc/pwnagotchi/config.toml"
REPO_RAW="https://raw.githubusercontent.com/AloreBB/silkdash-pwnagotchi/main"
BEGIN_MARKER="# >>> silkdash >>>"
END_MARKER="# <<< silkdash <<<"

# ── pretty output ──────────────────────────────────────────────
if [ -t 1 ]; then
  C='\033[36m'; G='\033[32m'; Y='\033[33m'; R='\033[31m'; B='\033[1m'; D='\033[2m'; N='\033[0m'
else
  C=''; G=''; Y=''; R=''; B=''; D=''; N=''
fi
info()  { printf "${C}›${N} %s\n" "$1"; }
ok()    { printf "${G}✓${N} %s\n" "$1"; }
warn()  { printf "${Y}!${N} %s\n" "$1"; }
die()   { printf "${R}✗${N} %s\n" "$1" >&2; exit 1; }

printf "\n${B}${C}▌ SilkDash for Pwnagotchi${N}\n\n"

# ── preflight checks ───────────────────────────────────────────
[ "$(id -u)" -eq 0 ] || die "Needs root. Re-run with: sudo bash install.sh"

if [ ! -d /etc/pwnagotchi ]; then
  die "This doesn't look like a Pwnagotchi (/etc/pwnagotchi not found).
       Run this ON your Pwnagotchi over SSH, not on your computer."
fi

command -v curl >/dev/null 2>&1 || command -v wget >/dev/null 2>&1 \
  || die "Neither curl nor wget found. Install one: sudo apt install curl"

# ── uninstall ──────────────────────────────────────────────────
if [ "${1:-}" = "--uninstall" ] || [ "${1:-}" = "-u" ]; then
  info "Removing SilkDash..."
  rm -f "$PLUGIN_DIR/$PLUGIN_NAME.py"
  if [ -f "$CONFIG_FILE" ]; then
    awk -v b="$BEGIN_MARKER" -v e="$END_MARKER" '
      $0==b {f=1; next}
      $0==e {f=0; next}
      !f {print}
    ' "$CONFIG_FILE" > "$CONFIG_FILE.tmp" && mv "$CONFIG_FILE.tmp" "$CONFIG_FILE"
  fi
  systemctl restart pwnagotchi 2>/dev/null || true
  ok "SilkDash removed."
  exit 0
fi

# ── download helper ────────────────────────────────────────────
fetch() { # fetch <url> <dest>
  if command -v curl >/dev/null 2>&1; then
    curl -sSL --fail "$1" -o "$2"
  else
    wget -qO "$2" "$1"
  fi
}

# ── 1. plugin directory ────────────────────────────────────────
mkdir -p "$PLUGIN_DIR"
ok "Plugin directory: $PLUGIN_DIR"

# ── 2. download the plugin ─────────────────────────────────────
info "Downloading silkdash.py..."
if ! fetch "$REPO_RAW/silkdash.py" "$PLUGIN_DIR/$PLUGIN_NAME.py"; then
  die "Download failed. Check the Pwnagotchi has internet access."
fi
ok "Plugin downloaded."

# ── 3. add config (idempotent + safe) ──────────────────────────
NEEDS_CONFIG=1
if [ -f "$CONFIG_FILE" ]; then
  if grep -q "$BEGIN_MARKER" "$CONFIG_FILE" || \
     grep -q "\[main\.plugins\.silkdash\]" "$CONFIG_FILE"; then
    NEEDS_CONFIG=0
  fi
fi

if [ "$NEEDS_CONFIG" -eq 1 ]; then
  info "Adding config to $CONFIG_FILE ..."
  touch "$CONFIG_FILE"
  cp -n "$CONFIG_FILE" "$CONFIG_FILE.bak.$(date +%s)" 2>/dev/null || true
  {
    echo ""
    echo "$BEGIN_MARKER"
    echo "[main.plugins.silkdash]"
    echo "enabled = true"
    echo "$END_MARKER"
  } >> "$CONFIG_FILE"
  ok "Config added (backup saved alongside)."
else
  info "Config already present — skipping."
fi

# ── 4. restart pwnagotchi ──────────────────────────────────────
info "Restarting pwnagotchi..."
systemctl restart pwnagotchi
sleep 2
if systemctl is-active --quiet pwnagotchi; then
  ok "Pwnagotchi is running."
else
  warn "Pwnagotchi is still starting up — give it ~30s then refresh."
fi

# ── 5. show the URL ────────────────────────────────────────────
IP="$(hostname -I 2>/dev/null | awk '{print $1}')"
PORT="$(grep -oE 'ui\.web\.port\s*=\s*[0-9]+' "$CONFIG_FILE" 2>/dev/null \
        | grep -oE '[0-9]+$' || echo 8080)"

echo ""
printf "${G}${B}✓ SilkDash installed!${N}\n"
printf "Open: ${C}http://${IP:-<pwnagotchi-ip>}:${PORT:-8080}/plugins/silkdash/${N}\n"
printf "${D}Uninstall anytime: sudo rm $PLUGIN_DIR/$PLUGIN_NAME.py && sudo systemctl restart pwnagotchi${N}\n\n"
