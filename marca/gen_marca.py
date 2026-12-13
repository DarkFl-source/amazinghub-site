"""Marca do Amazing Hub (proposta A, "hub de apps"), escolhida em 2026-12-12.

Gera todos os arquivos da marca nesta pasta. Uso: python marca/gen_marca.py
Cores iguais às do HappyScreen (HappyM/tools/gen_brand.py).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
NIGHT = (27, 21, 48)
NIGHT_2 = (60, 38, 100)
LAVENDER = (201, 182, 255)
PURPLE = (140, 110, 210)
EDGE = (90, 70, 150)
SUN = (255, 200, 87)
WHITE = (255, 255, 255)
BOLD = "C:/Windows/Fonts/segoeuib.ttf"
REG = "C:/Windows/Fonts/segoeui.ttf"
NAME = "Amazing Hub"
TAGLINE = "Simple apps for everyday moments"
SS = 4  # supersampling


def gradient(w, h):
    img = Image.new("RGBA", (w, h), NIGHT + (255,))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(NIGHT[i] + (NIGHT_2[i] - NIGHT[i]) * t) for i in range(3)) + (255,))
    return img


def sparkle(d, cx, cy, r, fill):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.28
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def draw_mark(d, cx, cy, s):
    """Símbolo centrado em (cx, cy); s = lado do quadrado que ele ocupa (o símbolo usa ~73% de s)."""
    R = s * 0.30
    nodes = [(cx + R * math.cos(math.radians(-90 + 60 * i)), cy + R * math.sin(math.radians(-90 + 60 * i)))
             for i in range(6)]
    for i, (x, y) in enumerate(nodes):
        d.line([(cx, cy), (x, y)], fill=PURPLE, width=max(1, int(s * 0.028)))
        nx, ny = nodes[(i + 1) % 6]
        d.line([(x, y), (nx, ny)], fill=EDGE, width=max(1, int(s * 0.014)))
    r = s * 0.062
    for x, y in nodes:
        d.ellipse([x - r, y - r, x + r, y + r], fill=LAVENDER)
    r = s * 0.135
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)
    sparkle(d, cx, cy, s * 0.085, NIGHT)


def icon(size, rounded=False, mark_scale=1.0):
    S = size * SS
    img = gradient(S, S)
    draw_mark(ImageDraw.Draw(img), S / 2, S / 2, S * mark_scale)
    if rounded:
        mask = Image.new("L", (S, S), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=S * 0.18, fill=255)
        img.putalpha(mask)
    return img.resize((size, size), Image.LANCZOS)


def mark_only(size):
    """Só o símbolo, fundo transparente."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw_mark(ImageDraw.Draw(img), S / 2, S / 2, S * 1.3)
    return img.resize((size, size), Image.LANCZOS)


def banner(w, h, safe_w, safe_h, tagline=True):
    """Capa: símbolo + nome (+ frase) centrados dentro da área segura safe_w x safe_h."""
    img = gradient(w * SS // 2, h * SS // 2)  # 2x basta para textos grandes
    k = SS // 2
    d = ImageDraw.Draw(img)
    sw, sh = safe_w * k, safe_h * k
    ms = sh * 0.95
    f1 = ImageFont.truetype(BOLD, int(sh * 0.36))
    f2 = ImageFont.truetype(REG, int(sh * 0.14))
    t1 = d.textlength(NAME, font=f1)
    t2 = d.textlength(TAGLINE, font=f2) if tagline else 0
    gap = ms * 0.08
    total = ms * 0.75 + gap + max(t1, t2)
    if total > sw:  # reduz tudo se não couber
        s = sw / total
        ms *= s
        f1 = ImageFont.truetype(BOLD, int(sh * 0.36 * s))
        f2 = ImageFont.truetype(REG, int(sh * 0.14 * s))
        t1, t2 = d.textlength(NAME, font=f1), d.textlength(TAGLINE, font=f2) if tagline else 0
        gap = ms * 0.08
        total = ms * 0.75 + gap + max(t1, t2)
    W, H = img.size
    x0 = (W - total) / 2
    draw_mark(d, x0 + ms * 0.75 / 2, H / 2, ms)
    tx = x0 + ms * 0.75 + gap
    if tagline:
        b1 = d.textbbox((0, 0), NAME, font=f1)
        b2 = d.textbbox((0, 0), TAGLINE, font=f2)
        h1, h2 = b1[3] - b1[1], b2[3] - b2[1]
        y = H / 2 - (h1 + h2 + h1 * 0.35) / 2
        d.text((tx, y - b1[1]), NAME, font=f1, fill=WHITE)
        d.text((tx, y + h1 + h1 * 0.35 - b2[1]), TAGLINE, font=f2, fill=LAVENDER)
    else:
        b1 = d.textbbox((0, 0), NAME, font=f1)
        d.text((tx, H / 2 - (b1[3] - b1[1]) / 2 - b1[1]), NAME, font=f1, fill=WHITE)
    return img.convert("RGB").resize((w, h), Image.LANCZOS)


def out(name):
    return os.path.join(HERE, name)


# Play Console → Página do desenvolvedor: ícone 512x512 (PNG 32 bits) e capa 4096x2304.
icon(512).convert("RGB").save(out("icone-512.png"))
banner(4096, 2304, 2800, 900).save(out("capa-play-4096x2304.png"))
# Foto de perfil (conta Google contact@ e canal do YouTube): quadrada, o Google corta em círculo.
icon(800, mark_scale=0.95).convert("RGB").save(out("perfil-800.png"))
# YouTube: banner 2560x1440, área segura (aparece em todo aparelho) 1546x423 no centro.
banner(2560, 1440, 1500, 400).save(out("youtube-banner-2560x1440.png"))
# Site: favicon, ícone da tela inicial do iPhone e símbolo transparente.
fav = icon(256, rounded=True)
fav.save(out("favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
icon(32, rounded=True).save(out("favicon-32.png"))
icon(180).convert("RGB").save(out("apple-touch-icon.png"))
mark_only(512).save(out("simbolo-transparente-512.png"))
banner(1200, 630, 1080, 380).save(out("compartilhamento-1200x630.png"))  # prévia ao mandar o link no WhatsApp etc.
print("ok")
