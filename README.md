# SilkDash - Hollow Knight Themed Dashboard for Pwnagotchi

A Hollow Knight / Silksong inspired web dashboard plugin for [Pwnagotchi](https://github.com/jayofelony/pwnagotchi). View your captured handshakes, cracked passwords, and Pwnagotchi face in a dark atmospheric Hallownest-themed interface.

![Pwnagotchi Plugin](https://img.shields.io/badge/pwnagotchi-plugin-purple)
![License](https://img.shields.io/badge/license-GPL3-blue)

## Features

- Live Pwnagotchi face display (auto-refreshes every 5s)
- Captured handshakes table with SSID, BSSID, size, and date
- Cracked passwords display (from wpa-sec potfile and .pcap.cracked files)
- Hunt tally stats (total handshakes, cracked count, success rate)
- Pixel art characters: The Knight, Grub, Cornifer, Quirrel, Elderbug
- Floating soul particles, silk thread backgrounds, bench save point footer
- Click-to-copy on cracked passwords
- Click the Grub to make it dance
- Fully responsive (works on mobile)
- No external dependencies beyond what Pwnagotchi already includes

## Installation

### One-command install (recommended)

SSH into your Pwnagotchi and run:

```bash
curl -sSL https://raw.githubusercontent.com/AloreBB/silkdash-pwnagotchi/main/install.sh | sudo bash
```

That's it — the script downloads the plugin, registers it in `config.toml`, and
restarts Pwnagotchi automatically. Then open:

```
http://<your-pwnagotchi-ip>:8080/plugins/silkdash/
```

### Manual install

If you prefer doing it by hand (or the one-liner is blocked):

```bash
# 1. download the plugin
sudo curl -sSL https://raw.githubusercontent.com/AloreBB/silkdash-pwnagotchi/main/silkdash.py \
  -o /usr/local/share/pwnagotchi/custom-plugins/silkdash.py

# 2. add to /etc/pwnagotchi/config.toml
printf '\n[main.plugins.silkdash]\nenabled = true\n' | sudo tee -a /etc/pwnagotchi/config.toml

# 3. restart
sudo systemctl restart pwnagotchi
```

### Uninstall

Three commands, no downloads needed:

```bash
sudo rm -f /usr/local/share/pwnagotchi/custom-plugins/silkdash.py
sudo sed -i '/silkdash/d' /etc/pwnagotchi/config.toml
sudo systemctl restart pwnagotchi
```

## How It Works

A single-file plugin. No API keys, no external services, no extra dependencies.
It reads your local `handshakes/` folder and renders everything through
Pwnagotchi's built-in Flask web server.

## Compatibility

Tested on Pwnagotchi v2.9.5+ (jayofelony fork) running on Raspberry Pi.

## License

GPL-3.0
