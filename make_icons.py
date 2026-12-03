"""Génère les icônes de l'app (symbole d'aérodrome des cartes aéronautiques : cercle magenta à taquets + piste)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).parent / "docs"
NAVY, MAGENTA, WHITE = (19, 32, 58), (226, 74, 166), (240, 244, 248)


def draw(size: int, pad: float) -> Image.Image:
    S = 1024
    im = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(im)
    c = S / 2
    r = (S / 2) * (1 - pad) * 0.62
    w = r * 0.22
    d.ellipse([c - r, c - r, c + r, c + r], outline=MAGENTA, width=int(w))
    for k in range(6):  # taquets = aérodrome avec services
        a = math.radians(k * 60 + 30)
        r1, r2 = r - w / 2, r + w * 1.25
        d.line([(c + r1 * math.cos(a), c + r1 * math.sin(a)), (c + r2 * math.cos(a), c + r2 * math.sin(a))],
               fill=MAGENTA, width=int(w * 0.8))
    a = math.radians(-40)  # piste
    L, T = r * 0.62, w * 0.62
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    pts = [(c + dx * L + nx * T, c + dy * L + ny * T), (c + dx * L - nx * T, c + dy * L - ny * T),
           (c - dx * L - nx * T, c - dy * L - ny * T), (c - dx * L + nx * T, c - dy * L + ny * T)]
    d.polygon(pts, fill=WHITE)
    return im.resize((size, size), Image.LANCZOS)


for size in (180, 192, 512):
    draw(size, 0.0).save(OUT / f"icon-{size}.png")
draw(512, 0.22).save(OUT / "icon-512-maskable.png")
print("icônes écrites dans", OUT)
