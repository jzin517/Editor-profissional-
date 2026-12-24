"""Fundos em alta resolução feitos por código (asfalto, marcas de pneu, luzes da cidade, neon).

Tudo é gerado aqui, sem nenhuma imagem de terceiros.
Uso: python3 texturas.py  ->  img/*.jpg
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
W, H = 1480, 2100  # A5 a ~254 dpi


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def asfalto(seed, base=(20, 22, 27), grain=26):
    rng = np.random.default_rng(seed)
    a = np.zeros((H, W, 3), np.float32) + np.array(base, np.float32)
    # grão fino + grão grosso (pedrinhas do asfalto)
    fino = rng.normal(0, grain, (H, W, 1))
    grosso = np.array(Image.fromarray(rng.normal(128, 60, (H // 6, W // 6)).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] - 128
    a += fino + grosso * 0.18
    pedras = rng.random((H, W)) > 0.9965
    a[pedras] += rng.uniform(25, 70, (pedras.sum(), 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def marcas_pneu(img, seed, n=9, alpha=110):
    rnd = random.Random(seed)
    lay = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(lay)
    for _ in range(n):
        x0, y0 = rnd.randint(-300, W), rnd.randint(0, H)
        pts = []
        ang = rnd.uniform(0, math.pi * 2)
        curv = rnd.uniform(-0.012, 0.012)
        for i in range(140):
            pts.append((x0, y0))
            ang += curv
            x0 += math.cos(ang) * 14
            y0 += math.sin(ang) * 14
        larg = rnd.choice([26, 34, 44])
        d.line(pts, fill=rnd.randint(alpha // 2, alpha), width=larg, joint="curve")
        if rnd.random() < 0.6:  # pneu duplo
            off = larg * 1.6
            d.line([(x + off * math.sin(ang), y) for x, y in pts], fill=rnd.randint(alpha // 3, alpha), width=larg - 8, joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(5))
    # textura de borracha
    n_ = Image.fromarray((np.random.default_rng(seed).random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    lay = Image.fromarray((np.asarray(lay, np.float32) * (0.55 + np.asarray(n_, np.float32) / 255 * 0.45)).astype(np.uint8))
    black = Image.new("RGB", img.size, (6, 6, 8))
    return Image.composite(black, img, lay)


def brilho(img, cx, cy, r, cor, forca=0.75):
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    m = np.clip(1 - dist, 0, 1) ** 2.2 * forca
    a = np.asarray(img, np.float32)
    c = np.array(rgb(cor), np.float32)
    a = a + (c - a * 0.25) * m[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def bokeh(img, seed, y0, y1, cores, n=70):
    rnd = random.Random(seed)
    lay = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y = rnd.randint(0, W), rnd.randint(y0, y1)
        r = rnd.randint(10, 46)
        c = rgb(rnd.choice(cores))
        k = rnd.uniform(0.25, 0.8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * k) for v in c))
    lay = lay.filter(ImageFilter.GaussianBlur(9))
    return Image.fromarray(np.clip(np.asarray(img, np.int32) + np.asarray(lay, np.int32), 0, 255).astype(np.uint8))


def predios(img, seed, base_y):
    """Silhueta de cidade à noite com janelas acesas."""
    rnd = random.Random(seed)
    # céu noturno acima da cidade
    a = np.asarray(img, np.float32).copy()
    sky = np.linspace(0, 1, base_y)[:, None, None]
    topo = np.array([8, 10, 26], np.float32)
    perto = np.array([34, 26, 48], np.float32)
    a[:base_y] = a[:base_y] * 0.35 + (topo * (1 - sky) + perto * sky) * 0.65
    img = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    x = -20
    while x < W:
        w = rnd.randint(90, 220)
        h = rnd.randint(260, 900)
        top = base_y - h
        d.rectangle((x, top, x + w, base_y), fill=(12, 13, 17))
        for wy in range(top + 30, base_y - 30, 46):
            for wx in range(x + 18, x + w - 24, 38):
                if rnd.random() < 0.3:
                    c = rnd.choice([(255, 196, 90), (255, 170, 60), (180, 220, 255), (255, 230, 160)])
                    k = rnd.uniform(0.35, 0.9)
                    d.rectangle((wx, wy, wx + 16, wy + 22), fill=tuple(int(v * k) for v in c))
        x += w + rnd.randint(-10, 20)
    return img


def rastros(img, seed, y, cor, n=18):
    """Rastros de luz (farol e lanterna em movimento)."""
    rnd = random.Random(seed)
    lay = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(lay)
    for _ in range(n):
        yy = y + rnd.randint(-140, 140)
        d.line([(-50, yy), (W + 50, yy + rnd.randint(-220, -60))], fill=rgb(cor if rnd.random() < 0.6 else "#ff3b3b"), width=rnd.randint(3, 9))
    lay = lay.filter(ImageFilter.GaussianBlur(4))
    glow = lay.filter(ImageFilter.GaussianBlur(22))
    a = np.asarray(img, np.int32) + np.asarray(lay, np.int32) + np.asarray(glow, np.int32) * 2
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def vinheta(img, k=0.75):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    m = 1 - np.clip(d - 0.55, 0, 1) * k
    return Image.fromarray((np.asarray(img, np.float32) * m[..., None]).clip(0, 255).astype(np.uint8))


def grade_neon(img, cor, y0):
    """Pista em perspectiva com linhas neon (estilo grid retrô)."""
    lay = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = rgb(cor)
    vx = W / 2
    for i in range(-14, 15):
        d.line([(vx, y0), (vx + i * 260, H + 200)], fill=c, width=3)
    y = y0
    step = 18
    while y < H:
        d.line([(0, y), (W, y)], fill=c, width=3)
        step *= 1.22
        y += step
    lay = lay.filter(ImageFilter.GaussianBlur(1.5))
    g = lay.filter(ImageFilter.GaussianBlur(14))
    a = np.asarray(img, np.int32) + (np.asarray(lay, np.int32) * 0.55).astype(np.int32) + (np.asarray(g, np.int32) * 0.9).astype(np.int32)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def capa():
    im = asfalto(1)
    im = marcas_pneu(im, 1, n=7)
    im = predios(im, 4, 1080)
    im = bokeh(im, 2, 500, 1100, ["#ff7a00", "#ffc400", "#18c5b0", "#ff3b3b"], 90)
    im = rastros(im, 3, 1500, "#ffc400")
    im = brilho(im, W * 0.5, H * 0.62, 1100, "#ff7a00", 0.7)
    return vinheta(im, 0.9)


TEMAS = {
    1: ("#dc2626", "pneu"), 2: ("#18c5b0", "cidade"), 3: ("#ffc400", "rastro"), 4: ("#2563eb", "grade"),
    5: ("#9b3cff", "pneu"), 6: ("#ffc400", "rastro"), 7: ("#22c55e", "cidade"), 8: ("#1e64ff", "sirene"),
    9: ("#ff3b3b", "grade"), 10: ("#94a3b8", "cidade"), 11: ("#ff7a00", "pneu"), 12: ("#18c5b0", "grade"), 13: ("#9b3cff", "cidade"),
}


def abertura(n):
    cor, tipo = TEMAS[n]
    im = asfalto(100 + n, grain=22)
    if tipo == "pneu":
        im = marcas_pneu(im, n, n=12, alpha=150)
        im = brilho(im, W * 0.75, H * 0.35, 1300, cor, 0.75)
    elif tipo == "cidade":
        im = predios(im, n, 1300)
        im = bokeh(im, n, 700, 1300, [cor, "#ffc400", "#ff7a00"], 80)
        im = brilho(im, W * 0.7, H * 0.3, 1200, cor, 0.6)
        im = marcas_pneu(im, n, n=5)
    elif tipo == "rastro":
        im = rastros(im, n, 1100, cor, 26)
        im = brilho(im, W * 0.65, H * 0.4, 1100, cor, 0.55)
        im = marcas_pneu(im, n, n=6)
    elif tipo == "grade":
        im = brilho(im, W * 0.5, H * 0.42, 1300, cor, 0.85)
        im = grade_neon(im, cor, int(H * 0.5))
    elif tipo == "sirene":
        im = brilho(im, W * 0.2, H * 0.3, 1100, "#1e64ff", 0.9)
        im = brilho(im, W * 0.85, H * 0.38, 1100, "#ff2a2a", 0.85)
        im = predios(im, n, 1300)
        im = marcas_pneu(im, n, n=8)
    return vinheta(im, 0.85)


def pagina():
    """Fundo das páginas de texto: asfalto bem escuro e discreto."""
    im = asfalto(7, base=(16, 18, 22), grain=9)
    im = marcas_pneu(im, 77, n=4, alpha=40)
    return vinheta(im, 0.45)


def main():
    os.makedirs(OUT, exist_ok=True)
    capa().save(os.path.join(OUT, "capa.jpg"), quality=86)
    pagina().save(os.path.join(OUT, "pagina.jpg"), quality=82)
    for n in TEMAS:
        abertura(n).save(os.path.join(OUT, f"parte{n}.jpg"), quality=86)
    print("ok", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
