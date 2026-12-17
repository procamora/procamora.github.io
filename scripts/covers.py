"""Cover images of the blog, drawn from scratch (no third-party logos).

- Post banners, static/covers/<name>.png (2400x467): dark background, network mesh and a
  centred icon + title + subtitle. Stack crops the sides (object-fit: cover), so the group is
  kept narrow and centred.
- Variants of each banner for the places where Stack crops it to another shape
  (layouts/_partials override them): static/covers/thumb/ (240x240, icon only: archives and
  search results), static/covers/tile/ (500x300, icon only: related articles) and
  static/covers/og/ (1200x630, icon + title: social preview).
- Category cards, content/categories/<Name>/cover.png (1200x630), in the terminal style of
  the sharing image.

Both are drawn at 2x and downscaled for antialiasing. Needs Pillow and the macOS fonts
(Avenir Next, SF Mono). Run from the repository root:

    python3 -m venv /tmp/covers-venv && /tmp/covers-venv/bin/pip install pillow
    /tmp/covers-venv/bin/python scripts/covers.py            # every banner and card
    /tmp/covers-venv/bin/python scripts/covers.py htb        # only some of them

Then run `make check`: the images must not carry metadata.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

K = 2
SC = 1.0  # drawing scale of the current variant
W, H = 2400 * K, 467 * K
FONT = "/System/Library/Fonts/Avenir Next.ttc"
BG_TOP, BG_BOT = (6, 17, 26), (11, 32, 45)
CYAN = (94, 214, 230)
GREEN = (80, 230, 140)
RED = (235, 80, 80)
TEXT = (150, 225, 235)
MUTED = (95, 135, 150)
PANEL = (10, 26, 36)
INNER = (16, 42, 56)
DIM = (45, 105, 120)

# Icon centre; CX is moved by render() so that icon + text stay centred
CX, CY = 930 * K, 233 * K
ICON_W, GAP, MAX_TEXT_W = 300, 90, 640  # 1x units


def font(style, size):
    for i in range(12):
        try:
            f = ImageFont.truetype(FONT, size, index=i)
        except OSError:
            break
        if f.getname()[1] == style:
            return f
    raise SystemExit(f"font style not found: {style}")


def u(v):
    return max(1, round(v * K * SC)) if v > 0 else round(v * K * SC)


def box(dx0, dy0, dx1, dy1):
    """Rectangle relative to the icon centre, in 1x units."""
    return [CX + u(dx0), CY + u(dy0), CX + u(dx1), CY + u(dy1)]


def glow(img, rect, radius=30):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x0, y0, x1, y1 = rect
    ImageDraw.Draw(g).rounded_rectangle([x0 - u(20), y0 - u(20), x1 + u(20), y1 + u(20)], u(radius), fill=CYAN + (55,))
    g = g.filter(ImageFilter.GaussianBlur(u(28)))
    img.paste(g, (0, 0), g)


# ---------- icons ----------

def icon_homelab(img, d):
    r = box(-150, -163, 150, 164)
    glow(img, r)
    d.rounded_rectangle(r, u(16), fill=PANEL, outline=CYAN, width=u(3))
    label = font("Demi Bold", u(20))
    pad, gap = u(18), u(9)
    uh = (r[3] - r[1] - 2 * pad - 5 * gap) / 6
    for i in range(6):
        y0 = r[1] + pad + i * (uh + gap)
        x0, x1 = r[0] + pad, r[2] - pad
        d.rounded_rectangle([x0, y0, x1, y0 + uh], u(7), fill=INNER, outline=DIM, width=u(2))
        cy = y0 + uh / 2
        d.text((x0 + u(16), cy), f"xx0{i}", font=label, fill=TEXT, anchor="lm")
        for j in range(5):
            vx = x0 + u(105) + j * u(18)
            d.line([(vx, cy - u(9)), (vx, cy + u(9))], fill=(45, 95, 110), width=u(4))
        for j, col in enumerate([GREEN, GREEN, CYAN]):
            lx = x1 - u(22) - j * u(22)
            d.ellipse([lx - u(5), cy - u(5), lx + u(5), cy + u(5)], fill=col)


def window(img, d, w=150, h=120):
    r = box(-w, -h, w, h)
    glow(img, r)
    d.rounded_rectangle(r, u(16), fill=PANEL, outline=CYAN, width=u(3))
    d.line([(r[0], r[1] + u(42)), (r[2], r[1] + u(42))], fill=CYAN, width=u(3))
    for j, col in enumerate([RED, (235, 190, 80), GREEN]):
        x = r[0] + u(26) + j * u(26)
        d.ellipse([x - u(7), r[1] + u(14), x + u(7), r[1] + u(28)], fill=col)
    return r


def icon_linux(img, d):
    r = window(img, d)
    mono = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", u(64))
    d.text((r[0] + u(36), r[1] + u(80)), ">_", font=mono, fill=GREEN, anchor="lt")
    for i, w in enumerate([170, 120]):
        y = r[1] + u(175) + i * u(26)
        d.line([(r[0] + u(40), y), (r[0] + u(40 + w), y)], fill=DIM, width=u(8))


def icon_windows(img, d):
    r = window(img, d)
    # two panes and a cursor
    d.rounded_rectangle([r[0] + u(28), r[1] + u(66), r[0] + u(140), r[3] - u(28)], u(8), fill=INNER, outline=DIM, width=u(2))
    d.rounded_rectangle([r[0] + u(160), r[1] + u(66), r[2] - u(28), r[3] - u(28)], u(8), fill=INNER, outline=DIM, width=u(2))
    cx, cy = r[2] - u(70), r[3] - u(80)
    d.polygon([(cx, cy), (cx, cy + u(62)), (cx + u(16), cy + u(48)), (cx + u(28), cy + u(72)),
               (cx + u(38), cy + u(67)), (cx + u(26), cy + u(44)), (cx + u(46), cy + u(44))], fill=TEXT, outline=PANEL)


def icon_android(img, d):
    r = box(-85, -150, 85, 150)
    glow(img, r)
    d.rounded_rectangle(r, u(26), fill=PANEL, outline=CYAN, width=u(4))
    d.rounded_rectangle([r[0] + u(14), r[1] + u(38), r[2] - u(14), r[3] - u(44)], u(8), fill=INNER, outline=DIM, width=u(2))
    d.rounded_rectangle([CX - u(28), r[1] + u(16), CX + u(28), r[1] + u(24)], u(4), fill=DIM)
    d.ellipse([CX - u(13), r[3] - u(34), CX + u(13), r[3] - u(8)], outline=CYAN, width=u(3))
    for i in range(3):
        for j in range(3):
            x, y = r[0] + u(30) + j * u(42), r[1] + u(70) + i * u(55)
            d.rounded_rectangle([x, y, x + u(30), y + u(30)], u(7), fill=[CYAN, GREEN, DIM][(i + j) % 3])


def icon_htb(img, d):
    # flag on a hill: capture the flag
    glow(img, box(-130, 70, 130, 150), radius=60)
    d.pieslice([CX - u(150), CY + u(60), CX + u(150), CY + u(260)], 180, 360, fill=INNER, outline=CYAN, width=u(3))
    px = CX - u(20)
    d.line([(px, CY + u(62)), (px, CY - u(140))], fill=TEXT, width=u(8))
    d.polygon([(px + u(4), CY - u(140)), (px + u(120), CY - u(105)), (px + u(4), CY - u(70))], fill=GREEN)


def icon_tryhackme(img, d):
    # target with a crosshair: guided practice rooms
    glow(img, box(-120, -120, 120, 120), radius=120)
    for rad, col, w in [(140, CYAN, 5), (100, DIM, 4), (60, CYAN, 4)]:
        d.ellipse([CX - u(rad), CY - u(rad), CX + u(rad), CY + u(rad)], outline=col, width=u(w))
    d.ellipse([CX - u(22), CY - u(22), CX + u(22), CY + u(22)], fill=RED)
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
        d.line([(CX + dx * u(115), CY + dy * u(115)), (CX + dx * u(165), CY + dy * u(165))], fill=TEXT, width=u(6))


def padlock(img, d, open_=False, color=CYAN):
    body = box(-95, -20, 95, 135)
    glow(img, body)
    sx0, sx1 = CX - u(62), CX + u(62)
    lift = u(45) if open_ else 0
    top = CY - u(140) - lift
    d.arc([sx0, top, sx1, top + u(150)], 180, 360, fill=color, width=u(18))
    d.line([(sx0 + u(9), top + u(75)), (sx0 + u(9), CY - u(20))], fill=color, width=u(18))
    d.line([(sx1 - u(9), top + u(75)), (sx1 - u(9), CY - u(20) if not open_ else top + u(105))], fill=color, width=u(18))
    d.rounded_rectangle(body, u(20), fill=PANEL, outline=color, width=u(5))
    d.ellipse([CX - u(20), CY + u(25), CX + u(20), CY + u(65)], fill=color)
    d.polygon([(CX - u(10), CY + u(55)), (CX + u(10), CY + u(55)), (CX + u(14), CY + u(100)), (CX - u(14), CY + u(100))], fill=color)


def icon_pentesting(img, d):
    padlock(img, d, open_=True, color=RED)


def icon_security(img, d):
    pts = [(CX, CY - u(150)), (CX + u(125), CY - u(105)), (CX + u(115), CY + u(30)),
           (CX, CY + u(150)), (CX - u(115), CY + u(30)), (CX - u(125), CY - u(105))]
    glow(img, box(-120, -140, 120, 140), radius=60)
    d.polygon(pts, fill=PANEL, outline=CYAN, width=u(5))
    inner = [(CX + (x - CX) * 0.8, CY + (y - CY) * 0.8) for x, y in pts]
    d.polygon(inner, fill=INNER, outline=DIM, width=u(2))
    d.line([(CX - u(50), CY), (CX - u(12), CY + u(40)), (CX + u(58), CY - u(45))], fill=GREEN, width=u(16), joint="curve")


def icon_programming(img, d):
    r = window(img, d)
    mono = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", u(110))
    d.text((CX, (r[1] + u(42) + r[3]) / 2), "</>", font=mono, fill=GREEN, anchor="mm")


def gear(d, cx, cy, ro, ri, teeth, color):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rad = ro if (i % 4) in (1, 2) else ri
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    d.polygon(pts, fill=PANEL, outline=color, width=u(4))
    d.ellipse([cx - ri * 0.42, cy - ri * 0.42, cx + ri * 0.42, cy + ri * 0.42], fill=INNER, outline=color, width=u(4))


def icon_software(img, d):
    glow(img, box(-130, -130, 130, 130), radius=120)
    gear(d, CX - u(35), CY + u(25), u(115), u(92), 10, CYAN)
    gear(d, CX + u(95), CY - u(80), u(62), u(48), 8, GREEN)


def icon_draft(img, d):
    r = box(-110, -145, 110, 145)
    glow(img, r)
    d.rounded_rectangle(r, u(14), fill=PANEL, outline=CYAN, width=u(4))
    for i, w in enumerate([150, 120, 160, 90, 140]):
        y = r[1] + u(45) + i * u(40)
        d.line([(r[0] + u(30), y), (r[0] + u(30 + w), y)], fill=DIM, width=u(8))
    pen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    p = ImageDraw.Draw(pen)
    px, py = CX + u(40), CY + u(10)
    p.rounded_rectangle([px - u(14), py - u(150), px + u(14), py + u(40)], u(4), fill=(235, 190, 80))
    p.polygon([(px - u(14), py + u(40)), (px + u(14), py + u(40)), (px, py + u(78))], fill=TEXT)
    p.rectangle([px - u(14), py - u(150), px + u(14), py - u(125)], fill=RED)
    pen = pen.rotate(-35, center=(px, py), resample=Image.BICUBIC)
    img.paste(pen, (0, 0), pen)


COVERS = {
    "homelab": ("Homelab", "Proxmox · Consul · Vault · Nomad", icon_homelab),
    "linux": ("Linux", "Console · Networking · Fedora · dnf · apt", icon_linux),
    "windows": ("Windows", "Console · Steganography", icon_windows),
    "android": ("Android", "ADB · TWRP · LineageOS", icon_android),
    "htb": ("Hack The Box", "Writeups · Web · Burp Suite", icon_htb),
    "tryhackme": ("TryHackMe", "Writeups · Rooms · CTF", icon_tryhackme),
    "pentesting": ("Pentesting", "Wi-Fi · Meterpreter · SQL", icon_pentesting),
    "security": ("Security", "Let's Encrypt · TLS · ECDSA", icon_security),
    "programming": ("Programming", "Python · Arduino · ESP8266", icon_programming),
    "software": ("Software", "Git · Python · PDF · Backups", icon_software),
    "draft": ("Draft", "Work in progress", icon_draft),
}

# Category cards: folder in content/categories -> (prompt path, title, subtitle)
CARDS = {
    "TryHackMe": ("~/tryhackme", "TryHackMe", "writeups · rooms · ctf"),
    "Linux": ("~/linux", "Linux", "console · networking · fedora · debian"),
    "Software": ("~/software", "Software", "git · python · pdf · backups"),
    "Pentesting": ("~/pentesting", "Pentesting", "wi-fi · meterpreter · sql"),
    "Prometeo": ("~/prometeo", "Prometeo", "pentesting lab · proxmox · terraform"),
    "Android": ("~/android", "Android", "adb · twrp · lineageos"),
    "HTB": ("~/htb", "Hack The Box", "writeups · web · burp suite"),
    "Security": ("~/security", "Security", "let's encrypt · tls · ecdsa"),
    "Windows": ("~/windows", "Windows", "console · steganography"),
    "Programacion": ("~/programming", "Programming", "python · arduino · esp8266"),
}


# variant folder -> (width, height, scale, with text, vertical centre as a fraction of height)
VARIANTS = {
    "": (2400, 467, 1.0, True, 0.5),
    "og": (1200, 630, 0.8, True, 0.5),
    "tile": (500, 300, 0.5, False, 0.4),
    "thumb": (240, 240, 0.6, False, 0.5),
}


def render(name, variant=""):
    global W, H, CX, CY, SC
    vw, vh, SC, with_text, cy = VARIANTS[variant]
    W, H = vw * K, vh * K
    title_text, subtitle, icon = COVERS[name]
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOT)))
    if vw > 300:  # faint network mesh, denser at the edges
        mesh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        m = ImageDraw.Draw(mesh)
        rnd = random.Random(42)
        pts = []
        while len(pts) < int(140 * vw * vh / (2400 * 467)) + 20:
            x, y = rnd.uniform(0, W), rnd.uniform(0, H)
            if rnd.random() > min(x, W - x) / (W / 2) * 1.3:
                pts.append((x, y))
        for a in pts:
            for b in sorted(pts, key=lambda b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)[1:3]:
                m.line([a, b], fill=CYAN + (38,), width=K)
        for x, y in pts:
            r = rnd.choice([3, 4, 6]) * K // 2
            m.ellipse([x - r, y - r, x + r, y + r], fill=CYAN + (90,))
        img.paste(mesh, (0, 0), mesh)
    CY = H * cy
    if with_text:
        title_font = font("Medium", round(u(120)))
        while title_font.getlength(title_text) > u(MAX_TEXT_W):
            title_font = font("Medium", title_font.size - K * 4)
        sub_font = font("Regular", round(u(34)))
        text_w = max(title_font.getlength(title_text), sub_font.getlength(subtitle))
        left = W / 2 - (u(ICON_W + GAP) + text_w) / 2
        CX = left + u(ICON_W) / 2
    else:
        CX = W / 2
    icon(img, ImageDraw.Draw(img))
    if with_text:
        d = ImageDraw.Draw(img)
        tx = left + u(ICON_W + GAP)
        d.text((tx, CY - u(10)), title_text, font=title_font, fill=TEXT, anchor="ls")
        d.text((tx + u(6), CY + u(52)), subtitle, font=sub_font, fill=MUTED, anchor="ls")
    out = "static/covers" + (f"/{variant}" if variant else "")
    os.makedirs(out, exist_ok=True)
    img.resize((vw, vh), Image.LANCZOS).save(f"{out}/{name}.png", optimize=True)
    SC = 1.0


def render_card(folder, out_path):
    """Terminal-style category card (1200x630)."""
    global SC
    SC = 1.0
    path, title_text, subtitle = CARDS[folder]
    cw, ch = 1200 * K, 630 * K
    mono = "/System/Library/Fonts/SFNSMono.ttf"
    img = Image.new("RGB", (cw, ch), (13, 17, 23))
    shadow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([u(60), u(70), u(1140), u(580)], u(14), fill=(0, 0, 0, 160))
    shadow = shadow.filter(ImageFilter.GaussianBlur(u(20)))
    img.paste(shadow, (0, 0), shadow)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([u(60), u(60), u(1140), u(570)], u(14), fill=(22, 27, 34), outline=(48, 54, 61), width=u(1))
    d.rounded_rectangle([u(60), u(60), u(1140), u(106)], u(14), fill=(33, 38, 45))
    d.rectangle([u(60), u(92), u(1140), u(106)], fill=(33, 38, 45))
    for j, col in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        x = u(89) + j * u(25)
        d.ellipse([x - u(7), u(76), x + u(7), u(90)], fill=col)
    small = ImageFont.truetype(mono, u(18))
    d.text((u(600), u(83)), "procamora@fireroot: ~", font=small, fill=(139, 148, 158), anchor="mm")
    prompt = ImageFont.truetype(mono, u(28))
    d.text((u(130), u(215)), "#>", font=prompt, fill=(63, 185, 80), anchor="ls")
    d.text((u(130) + prompt.getlength("#> "), u(215)), f"cd {path}", font=prompt, fill=(139, 148, 158), anchor="ls")
    big = ImageFont.truetype(mono, u(96))
    big.set_variation_by_name("Bold")
    d.text((u(128), u(345)), title_text, font=big, fill=(240, 246, 252), anchor="ls")
    d.text((u(130), u(425)), subtitle, font=prompt, fill=(88, 166, 255), anchor="ls")
    d.rectangle([u(130), u(442), u(146), u(472)], fill=(63, 185, 80))
    img.resize((1200, 630), Image.LANCZOS).save(out_path, optimize=True)


if __name__ == "__main__":
    names = sys.argv[1:]
    for n in names or COVERS:
        if n in COVERS:
            for variant in VARIANTS:
                render(n, variant)
    for folder in names or CARDS:
        if folder in CARDS:
            render_card(folder, f"content/categories/{folder}/cover.png")
