"""Ilustrações vetoriais originais do e-book (motos, ícones e mapa ilustrativo).

Nenhuma arte, ícone ou captura do jogo é usada: tudo aqui é desenhado do zero.
"""
import math
import random

INK = "#0f1115"


def moto(tipo="naked", cor="#ff7a00", w=220, grau=0, piloto=False, cor2="#1b1f27"):
    piloto = False  # silhueta de piloto desativada (fica mais limpo)
    """Moto de lado. tipo: naked, trail, esportiva, bigtrail, pop. grau: graus de empinada."""
    rr = 34 if tipo != "pop" else 28  # raio da roda
    ry = 112
    rx_back, rx_front = 62, 238
    if tipo in ("trail", "bigtrail"):
        rr = 37
    parts = []

    def wheel(cx, knob=False):
        s = f'<circle cx="{cx}" cy="{ry}" r="{rr}" fill="{INK}"/>'
        if knob:
            s += "".join(f'<rect x="{cx - 3}" y="{ry - rr - 3}" width="6" height="6" fill="{INK}" transform="rotate({a} {cx} {ry})"/>' for a in range(0, 360, 20))
        s += f'<circle cx="{cx}" cy="{ry}" r="{rr - 9}" fill="#3a404c"/><circle cx="{cx}" cy="{ry}" r="{rr - 14}" fill="#8a93a3"/>'
        s += "".join(f'<path d="M{cx} {ry} L{cx + (rr - 14) * math.cos(math.radians(a)):.1f} {ry + (rr - 14) * math.sin(math.radians(a)):.1f}" stroke="#3a404c" stroke-width="3"/>' for a in range(0, 360, 60))
        s += f'<circle cx="{cx}" cy="{ry}" r="6" fill="{INK}"/>'
        return s

    knob = tipo in ("trail", "bigtrail")
    parts.append(wheel(rx_back, knob))
    parts.append(wheel(rx_front, knob))
    # balança e garfo
    parts.append(f'<path d="M{rx_back} {ry} L132 92" stroke="#2a2f39" stroke-width="9" stroke-linecap="round"/>')
    fork_top = (214, 40) if tipo in ("trail", "bigtrail") else (210, 50)
    parts.append(f'<path d="M{rx_front} {ry} L{fork_top[0]} {fork_top[1]}" stroke="#c9ced8" stroke-width="9" stroke-linecap="round"/>')
    # motor
    parts.append(f'<path d="M112 76 h62 l10 34 h-68 z" fill="#2a2f39" stroke="#0f1115" stroke-width="2"/><rect x="124" y="84" width="40" height="18" rx="3" fill="#6b7383"/><path d="M128 88 h32 M128 93 h32 M128 98 h32" stroke="#2a2f39" stroke-width="1.5"/>')
    # escapamento
    if tipo == "esportiva":
        parts.append(f'<path d="M150 104 L96 96 l-10 -10 l18 -4 z" fill="#9aa3b2"/>')
    else:
        parts.append(f'<path d="M150 106 L70 92" stroke="#9aa3b2" stroke-width="8" stroke-linecap="round"/><rect x="56" y="80" width="30" height="13" rx="5" fill="#c9ced8" transform="rotate(-10 70 86)"/>')
    # carenagem / tanque / banco por tipo (silhuetas encorpadas)
    parts.append(f'<path d="M{rx_back - 30} {ry - 36} Q{rx_back} {ry - 62} {rx_back + 26} {ry - 42}" fill="none" stroke="{cor}" stroke-width="10" stroke-linecap="round"/>')  # paralama traseiro
    if tipo == "esportiva":
        parts.append(f'<path d="M84 74 L124 50 L188 38 L236 58 L230 96 L188 108 L118 104 Z" fill="{cor}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(f'<path d="M192 40 L234 58 L242 48 L214 30 Z" fill="#9fd8ff" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<path d="M40 60 L100 52 L120 64 L46 74 Z" fill="{cor}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(f'<path d="M96 56 L128 50 L134 60 L100 66 Z" fill="{cor2}"/>')
        parts.append(f'<path d="M140 74 L206 66 L214 84 L150 92 Z" fill="#fff" opacity=".25"/>')
        parts.append(f'<text x="168" y="88" font-family="Arial" font-weight="900" font-style="italic" font-size="14" fill="#fff" opacity=".9">GRAU</text>')
    elif tipo in ("trail", "bigtrail"):
        parts.append(f'<path d="M104 64 L168 44 L204 52 L198 80 L132 90 L110 84 Z" fill="{cor}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(f'<path d="M40 52 L112 54 L108 68 L44 66 Z" fill="{cor2}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<path d="M30 56 L46 46 L56 54" fill="none" stroke="{cor}" stroke-width="8" stroke-linecap="round"/>')
        parts.append(f'<path d="M200 34 L240 38 L230 50 L202 50 Z" fill="{cor}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<path d="M150 56 L190 50 L192 62 L154 68 Z" fill="#fff" opacity=".35"/>')
        if tipo == "bigtrail":
            parts.append(f'<path d="M184 42 L210 18 L226 22 L208 46 Z" fill="#9fd8ff" stroke="{INK}" stroke-width="2"/><rect x="14" y="40" width="40" height="32" rx="5" fill="#3a404c" stroke="{INK}" stroke-width="2"/>')
    elif tipo == "pop":
        parts.append(f'<path d="M96 80 L146 70 L190 48 L212 56 L186 96 L118 100 Z" fill="{cor}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(f'<path d="M52 70 L126 66 L128 80 L58 84 Z" fill="{cor2}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<rect x="20" y="58" width="34" height="18" rx="3" fill="#3a404c" stroke="{INK}" stroke-width="2"/>')
    else:  # naked
        parts.append(f'<path d="M108 66 Q146 36 196 46 L204 68 L182 90 L124 92 Z" fill="{cor}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(f'<path d="M46 62 L118 58 L114 74 L52 76 Z" fill="{cor2}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<path d="M36 66 L52 54 L66 58" fill="none" stroke="{cor}" stroke-width="9" stroke-linecap="round"/>')
        parts.append(f'<path d="M150 52 Q172 46 192 52 L194 62 L154 64 Z" fill="#fff" opacity=".35"/>')
    parts.append(f'<path d="M{rx_front - 18} {ry - 38} Q{rx_front} {ry - 50} {rx_front + 20} {ry - 36}" fill="none" stroke="{cor}" stroke-width="7" stroke-linecap="round"/>')  # paralama dianteiro
    # guidão e farol
    hb = (fork_top[0] - 6, fork_top[1] - 8)
    parts.append(f'<path d="M{fork_top[0]} {fork_top[1]} L{hb[0]} {hb[1]} L{hb[0] - 18} {hb[1] - 4}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    parts.append(f'<circle cx="{fork_top[0] + 10}" cy="{fork_top[1] + 10}" r="9" fill="#fff6b0" stroke="{INK}" stroke-width="3"/>')
    if piloto:
        parts.append(f'<path d="M104 58 L136 18 L160 30 L176 46" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append(f'<path d="M104 58 L136 18" fill="none" stroke="#2563eb" stroke-width="10" stroke-linecap="round"/>')
        parts.append(f'<path d="M110 60 L150 72 L150 96" fill="none" stroke="#1f2937" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append(f'<circle cx="140" cy="6" r="15" fill="{cor}" stroke="{INK}" stroke-width="3"/><path d="M134 2 h18 v8 h-18 z" fill="#1f2937"/>')
    g = "".join(parts)
    if grau:
        g = f'<g transform="rotate({-grau} {rx_back} {ry + rr})">{g}</g>'
    h = w * 0.62
    return f'<svg class="mt" xmlns="http://www.w3.org/2000/svg" viewBox="10 -40 290 186" width="{w}" height="{h:.0f}">{g}</svg>'


# ---------------- ícones (estilo "selo" redondo, desenho próprio) ----------------
GLYPH = {
    "voce": ('#2563eb', '<path d="M12 4 L19 20 L12 16 L5 20 Z" fill="#fff"/>'),
    "casa": ('#e11d48', '<path d="M5 12 L12 5 L19 12 V19 H14 V14 H10 V19 H5 Z" fill="#fff"/>'),
    "garagem": ('#4338ca', '<path d="M4 11 L12 5 L20 11 V19 H4 Z" fill="#fff"/><path d="M7 13 H17 M7 15.5 H17 M7 18 H17" stroke="#4338ca" stroke-width="1.4"/>'),
    "posto": ('#ea580c', '<rect x="6" y="6" width="8" height="13" rx="1.5" fill="#fff"/><rect x="7.5" y="8" width="5" height="3" fill="#ea580c"/><path d="M14 9 L17 11 V17 a1.5 1.5 0 0 0 3 0 V10" fill="none" stroke="#fff" stroke-width="1.6"/>'),
    "oficina": ('#111827', '<path d="M15 5 a4 4 0 0 0 -4 5.2 L5.5 15.7 a1.6 1.6 0 0 0 2.3 2.3 L13.3 12.5 A4 4 0 0 0 18.5 8.5 L16 11 L13.6 10.4 L13 8 Z" fill="#facc15"/>'),
    "desmanche": ('#7c2d12', '<circle cx="12" cy="12" r="5" fill="none" stroke="#fff" stroke-width="2.2"/><path d="M12 4 v3 M12 17 v3 M4 12 h3 M17 12 h3 M6.3 6.3 l2 2 M15.7 15.7 l2 2 M6.3 17.7 l2 -2 M15.7 8.3 l2 -2" stroke="#fff" stroke-width="2"/>'),
    "mercado": ('#0b0d10', '<circle cx="12" cy="10.5" r="5.5" fill="#fff"/><circle cx="10" cy="10" r="1.4" fill="#0b0d10"/><circle cx="14" cy="10" r="1.4" fill="#0b0d10"/><rect x="9.5" y="15" width="5" height="3" fill="#fff"/><path d="M11 15 v3 M13 15 v3" stroke="#0b0d10" stroke-width=".8"/>'),
    "eletricista": ('#eab308', '<path d="M13 4 L7 13 H11 L10 20 L17 10 H13 Z" fill="#111827"/>'),
    "lenhador": ('#b45309', '<rect x="5" y="9" width="14" height="6" rx="3" fill="#fde68a"/><circle cx="17" cy="12" r="2.2" fill="#b45309" stroke="#fde68a"/><path d="M8 7 l3 -3 M12 7 l2 -3" stroke="#fde68a" stroke-width="1.6"/>'),
    "entrega": ('#dc2626', '<rect x="6" y="9" width="12" height="9" rx="1.5" fill="#fff"/><path d="M9 9 a3 3 0 0 1 6 0" fill="none" stroke="#fff" stroke-width="1.8"/>'),
    "estacionamento": ('#f8fafc', '<text x="12" y="16.5" font-family="Arial" font-weight="900" font-size="12" text-anchor="middle" fill="#111827">P</text>'),
    "missao": ('#1d4ed8', '<path d="M12 4 a5 5 0 0 1 5 5 c0 4 -5 10 -5 10 s-5 -6 -5 -10 a5 5 0 0 1 5 -5 z" fill="#fff"/><circle cx="12" cy="9" r="2" fill="#1d4ed8"/>'),
    "destino": ('#db2777', '<path d="M12 4 a5 5 0 0 1 5 5 c0 4 -5 10 -5 10 s-5 -6 -5 -10 a5 5 0 0 1 5 -5 z" fill="#fff"/><circle cx="12" cy="9" r="2" fill="#db2777"/>'),
    "caixa": ('#0f766e', '<rect x="6" y="5" width="12" height="14" rx="2" fill="#fff"/><rect x="8" y="7" width="8" height="4" fill="#0f766e"/><rect x="9" y="14" width="6" height="2" fill="#0f766e"/>'),
    "policia": ('#1e3a8a', '<path d="M12 4 L18 7 V12 C18 16 15 18.5 12 20 C9 18.5 6 16 6 12 V7 Z" fill="#fff"/><path d="M12 8 l1.2 2.4 2.6.4 -1.9 1.8.5 2.6 -2.4-1.3 -2.4 1.3.5-2.6 -1.9-1.8 2.6-.4z" fill="#1e3a8a"/>'),
    "leilao": ('#f59e0b', '<path d="M6 17 l6 -6 M9 6 l6 6 M11.5 4.5 l6 6 M7.5 7.5 l6 6" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><rect x="5" y="18" width="10" height="2" fill="#fff"/>'),
    "autoescola": ('#16a34a', '<rect x="5" y="7" width="14" height="10" rx="2" fill="#fff"/><circle cx="9" cy="12" r="2" fill="#16a34a"/><path d="M12.5 10.5 h4 M12.5 13.5 h3" stroke="#16a34a" stroke-width="1.5"/>'),
    "lavarapido": ('#0284c7', '<path d="M12 4 C12 4 7 10 7 13.5 a5 5 0 0 0 10 0 C17 10 12 4 12 4 z" fill="#fff"/>'),
    "grau": ('#9333ea', '<path d="M5 16 a3 3 0 1 0 0.1 0 M15 10 a3 3 0 1 0 0.1 0 M7 15 L13 9" stroke="#fff" stroke-width="2" fill="none"/>'),
    "dinheiro": ('#16a34a', '<text x="12" y="17" font-family="Arial" font-weight="900" font-size="13" text-anchor="middle" fill="#fff">$</text>'),
    "sujo": ('#b45309', '<text x="12" y="17" font-family="Arial" font-weight="900" font-size="13" text-anchor="middle" fill="#fde68a">$</text>'),
    "estrela": ('#facc15', '<path d="M12 4 l2.3 4.8 5.2.7 -3.8 3.6.9 5.2 -4.6-2.5 -4.6 2.5.9-5.2 -3.8-3.6 5.2-.7z" fill="#111827"/>'),
    "chave": ('#64748b', '<circle cx="9" cy="12" r="3.5" fill="none" stroke="#fff" stroke-width="2"/><path d="M12.5 12 H19 M17 12 v3 M15 12 v2" stroke="#fff" stroke-width="2"/>'),
    "alicate": ('#dc2626', '<path d="M6 18 L12 11 M18 18 L12 11 M12 11 L9 5 M12 11 L15 5" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>'),
    "bloqueador": ('#334155', '<rect x="9" y="7" width="6" height="12" rx="1.5" fill="#fff"/><path d="M12 7 V3 M8 5 a5 5 0 0 1 8 0" stroke="#fff" stroke-width="1.6" fill="none"/>'),
    "t": ('#57534e', '<path d="M6 7 H18 M12 7 V20" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'),
    "c4": ('#b91c1c', '<rect x="7" y="6" width="10" height="13" rx="2" fill="#fff"/><rect x="9" y="9" width="6" height="2" fill="#b91c1c"/><path d="M12 6 V3 L15 2" stroke="#fff" stroke-width="1.5" fill="none"/>'),
    "drone": ('#0e7490', '<path d="M6 8 L18 16 M18 8 L6 16" stroke="#fff" stroke-width="2"/><circle cx="6" cy="8" r="2.5" fill="#fff"/><circle cx="18" cy="8" r="2.5" fill="#fff"/><circle cx="6" cy="16" r="2.5" fill="#fff"/><circle cx="18" cy="16" r="2.5" fill="#fff"/>'),
    "gasolina": ('#ea580c', '<path d="M7 8 L11 4 H17 V20 H7 Z" fill="#fff"/><rect x="9.5" y="10" width="5" height="5" fill="#ea580c"/>'),
}


def ic(nome, size=28):
    bg, g = GLYPH[nome]
    stroke = "#0f1115" if bg in ("#f8fafc",) else "#ffffff"
    return (f'<svg class="ic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{size}" height="{size}">'
            f'<circle cx="12" cy="12" r="11" fill="{bg}" stroke="{stroke}" stroke-width="1.4"/>{g}</svg>')


def mapa(w=520):
    """Mapa ILUSTRATIVO (cidade inventada, só para mostrar os ícones)."""
    rnd = random.Random(11)
    p = ['<rect width="400" height="300" fill="#c9c08a"/>']
    # mar e rio
    p.append('<path d="M360 0 H400 V300 H340 Q352 200 345 120 Q340 50 360 0 Z" fill="#2f7f86"/>')
    p.append('<path d="M0 250 Q120 236 200 252 T345 246" fill="none" stroke="#3b8f96" stroke-width="9"/>')
    # quarteirões
    for _ in range(46):
        x, y = rnd.randint(20, 320), rnd.randint(20, 230)
        p.append(f'<rect x="{x}" y="{y}" width="{rnd.randint(10, 26)}" height="{rnd.randint(8, 20)}" fill="{rnd.choice(["#b9b6aa", "#a8a69c", "#d29a5c", "#c4c2b8"])}"/>')
    # ruas
    for d in ("M0 80 H340", "M0 170 H345", "M90 0 V300", "M220 0 V250", "M150 80 Q180 120 220 170", "M220 40 H360"):
        p.append(f'<path d="{d}" stroke="#7b7b78" stroke-width="10" fill="none"/>')
    p.append('<path d="M290 0 V250" stroke="#8e8e8a" stroke-width="16"/><path d="M290 0 V250" stroke="#e5e7eb" stroke-width="1.5" stroke-dasharray="8 8"/>')
    # campo de futebol e favela
    p.append('<rect x="240" y="190" width="40" height="28" fill="#3f9b4a" stroke="#fff"/><path d="M260 190 V218" stroke="#fff"/>')
    for _ in range(40):
        x, y = rnd.randint(20, 80), rnd.randint(185, 240)
        p.append(f'<rect x="{x}" y="{y}" width="6" height="5" fill="{rnd.choice(["#d29a5c", "#c87f4a", "#b9b6aa"])}"/>')
    pins = [("casa", 40, 205), ("garagem", 118, 60), ("posto", 200, 95), ("oficina", 70, 140), ("desmanche", 160, 205), ("mercado", 30, 270),
            ("eletricista", 250, 130), ("lenhador", 330, 270), ("entrega", 130, 120), ("estacionamento", 235, 60), ("missao", 180, 150),
            ("caixa", 105, 185), ("policia", 255, 30), ("autoescola", 312, 100), ("lavarapido", 60, 100), ("grau", 270, 160), ("voce", 200, 125)]
    for n, x, y in pins:
        p.append(f'<g transform="translate({x - 9} {y - 9}) scale(.75)">' + ic(n, 24).replace('<svg class="ic" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">', "").replace("</svg>", "") + "</g>")
    return f'<svg class="mapa" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="{w}">' + "".join(p) + "</svg>"


def asfalto_svg():
    rnd = random.Random(3)
    marks = "".join(f'<path d="M{rnd.randint(-50, 400)} {rnd.randint(0, 600)} q{rnd.randint(40, 120)} {rnd.randint(-40, 40)} {rnd.randint(120, 260)} {rnd.randint(-60, 60)}" stroke="#000" stroke-opacity=".35" stroke-width="{rnd.choice([6, 9, 12])}" fill="none" stroke-linecap="round"/>' for _ in range(10))
    return marks


def cidade(seed=1, cor='#ff7a00'):
    """Silhueta vetorial de prédios com janelas acesas (leve, sem imagem)."""
    import random
    r = random.Random(seed)
    out = ['<svg class="city" viewBox="0 0 400 160" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">']
    for camada, (base, alt, tom, jan) in enumerate([(160, (40, 95), '#191c24', .10), (160, (25, 70), '#14171e', .22)]):
        x = -5
        while x < 400:
            w = r.randint(18, 42); h = r.randint(*alt)
            out.append(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{tom}"/>')
            for yy in range(base - h + 6, base - 4, 7):
                for xx in range(x + 4, x + w - 4, 6):
                    if r.random() < jan:
                        c = cor if r.random() < .35 else '#ffd27a'
                        out.append(f'<rect x="{xx}" y="{yy}" width="2.6" height="3.2" fill="{c}" opacity="{r.uniform(.35,.9):.2f}"/>')
            x += w + r.randint(0, 3)
    out.append('</svg>')
    return ''.join(out)


def velocidade(seed=1, cor='#ff7a00'):
    """Linhas de velocidade vetoriais."""
    import random
    r = random.Random(seed)
    out = ['<svg class="spd" viewBox="0 0 400 120" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">']
    for _ in range(16):
        y = r.uniform(5, 115); x = r.uniform(-60, 260); w = r.uniform(60, 200)
        c = cor if r.random() < .6 else '#ffffff'
        out.append(f'<rect x="{x:.0f}" y="{y:.1f}" width="{w:.0f}" height="{r.uniform(.6,2.2):.1f}" rx="1" fill="{c}" opacity="{r.uniform(.15,.55):.2f}"/>')
    out.append('</svg>')
    return ''.join(out)
