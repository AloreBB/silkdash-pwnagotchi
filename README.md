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

1. Copy the plugin file:

```bash
sudo cp silkdash.py /usr/local/share/pwnagotchi/custom-plugins/
```

2. Add to your `/etc/pwnagotchi/config.toml`:

```toml
[main.plugins.silkdash]
enabled = true
```

3. Restart Pwnagotchi:

```bash
sudo systemctl restart pwnagotchi
```

4. Open in your browser:

```
http://<your-pwnagotchi-ip>:8080/plugins/silkdash/
```

## How It Works

SilkDash is a single-file Pwnagotchi plugin that:

- Serves an HTML dashboard via Flask (Pwnagotchi's built-in web server)
- Reads `.pcap` files from `/home/pi/handshakes/` for captured handshakes
- Reads `wpa-sec.cracked.potfile` and `.pcap.cracked` files for cracked passwords
- Uses the native `/ui` endpoint for the live Pwnagotchi face
- All pixel art characters are inline SVGs with `shape-rendering: crispEdges`

No API keys, no external services, no extra dependencies.

## Compatibility

Tested on Pwnagotchi v2.9.5+ (jayofelony fork) running on Raspberry Pi.

## License

GPL-3.0
