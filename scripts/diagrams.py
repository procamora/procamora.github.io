#!/usr/bin/env python3
"""Architecture diagram of the homelab introduction article, drawn from scratch.

Static SVG with fixed positions: the blog CSP does not allow the Mermaid script, and this
gives full control of the layout. Logos live in design/diagrams/icons/ (embedded in the
SVG), so it runs offline with the standard library only:

    python3 scripts/diagrams.py

To add a service: drop its logo (SVG or PNG) in the icons folder and add
("file-name", "Label") to the tier. Five or six per tier at most.
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "design/diagrams/icons"
OUT = ROOT / "content/post/Homelab/homelab-introduccion/arquitectura.svg"
W, H = 1000, 1090
INK, MUTED, LINE = "#0f172a", "#475569", "#94a3b8"
# Single-colour logos: brand colour that replaces "currentColor"
COLORS = {"mikrotik": "#293239", "proxmox": "#E57000", "traefik": "#24A1C1", "authentik": "#FD4B2D",
          "homeassistant": "#18BCF2", "mqtt": "#660066", "frigate": INK}
o = []

def box(x, y, w, h, fill="#ffffff", stroke="#cbd5e1", dash=False, r=12):
    d = ' stroke-dasharray="6 5"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>')

def text(x, y, s, size=18, color=INK, anchor="middle", bold=False):
    b = ' font-weight="700"' if bold else ""
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{b}>{s}</text>')

def icon(name, x, y, size=40):
    png = ICONS / f"{name}.png"
    if png.exists():
        mime, raw = "image/png", png.read_bytes()
    else:
        svg = (ICONS / f"{name}.svg").read_text()
        mime, raw = "image/svg+xml", svg.replace("currentColor", COLORS.get(name, "#334155")).encode()
    data = base64.b64encode(raw).decode()
    w = size * 2.3 if name == "bind" else size
    x -= (w - size) / 2
    o.append(f'<image x="{x}" y="{y}" width="{w}" height="{size}" href="data:{mime};base64,{data}"/>')

def card(x, y, w, ic, title, sub="", h=72):
    box(x, y, w, h)
    icon(ic, x + 14, y + (h - 40) / 2)
    text(x + 66, y + (h / 2 - 3 if sub else h / 2 + 6), title, 18, anchor="start", bold=True)
    if sub:
        text(x + 66, y + h / 2 + 18, sub, 14, MUTED, "start")

def arrow(d):
    o.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="2" marker-end="url(#a)"/>')

# Edge
card(400, 16, 200, "internet", "Internet")
card(140, 128, 300, "cloudflare", "Cloudflare", "DNS · Tunnel · Access")
card(560, 128, 300, "netbird", "NetBird", "ZTNA / VPN")
card(320, 240, 360, "mikrotik", "MikroTik", "router · firewall · DHCP")
arrow("M400 52 H290 V124"); arrow("M600 52 H710 V124")
arrow("M290 200 V220 H430 V236"); arrow("M710 200 V220 H570 V236")
arrow("M500 312 V340")

# Cluster
box(20, 344, 960, 612, "#f8fafc", "#E57000")
icon("proxmox", 40, 360, 34)
text(84, 384, "Proxmox VE · 6 nodes · LXC &amp; KVM", 20, anchor="start", bold=True)

def tier(y, h, name, label, items, dash=False):
    box(40, y, 920, h, "#ffffff", "#cbd5e1", dash, 10)
    text(58, y + h / 2 - 4, name, 19, anchor="start", bold=True)
    text(58, y + h / 2 + 18, label, 14, MUTED, "start")
    step = 720 / max(len(items), 5)
    for i, (ic, t) in enumerate(items):
        cx = 230 + step * i + step / 2
        icon(ic, cx - 20, y + h / 2 - 32)
        text(cx, y + h / 2 + 30, t, 14)

tier(408, 92, "tier0", "outside Nomad", [("bind", "DNS"), ("consul", "Consul"), ("vault", "Vault"),
     ("nomad", "Nomad"), ("traefik", "Traefik"), ("authentik", "Authentik"), ("glusterfs", "GlusterFS")], True)
tier(510, 82, "tier1", "ingress", [("traefik", "Traefik"), ("registry", "Registry"),
     ("prometheus", "Prometheus"), ("grafana", "Grafana"), ("semaphore", "Semaphore")])
tier(598, 82, "tier2", "databases", [("mariadb", "MariaDB"), ("postgresql", "PostgreSQL"),
     ("redis", "Redis"), ("haproxy", "HAProxy"), ("influxdb", "InfluxDB")])
tier(686, 82, "tier3", "smarthome", [("homeassistant", "Home Assistant"), ("mqtt", "MQTT"),
     ("esphome", "ESPHome"), ("zigbee2mqtt", "Zigbee2MQTT"), ("node-red", "Node-RED")])
tier(774, 82, "tier4", "security &amp; media", [("frigate", "Frigate"), ("wazuh", "Wazuh"), ("immich", "Immich"),
     ("calibre-web", "Calibre-Web"), ("navidrome", "Navidrome")])
tier(862, 82, "tier5", "daily services", [("vikunja", "Vikunja"), ("joplin", "Joplin"), ("homer", "Homer"),
     ("it-tools", "IT Tools"), ("github", "CI runner")])

# Outside the cluster
arrow("M135 956 V988"); arrow("M620 956 V988")
text(146, 972, "NFS", 14, MUTED, "start"); text(631, 972, "backups", 14, MUTED, "start")
card(20, 992, 230, "nas", "NAS 1", "quorum · NFS", 80)
card(290, 992, 230, "nas", "NAS 2", "cold backup", 80)
card(540, 992, 200, "pbs", "PBS", "backups", 80)
card(760, 992, 220, "raspberry-pi", "Raspberry Pi 4", "quorum · qdevice", 80)
arrow("M250 1032 H286")

OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    'font-family="Lato, Segoe UI, Helvetica, Arial, sans-serif">'
    f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker></defs>'
    f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + "".join(o) + "</svg>")

