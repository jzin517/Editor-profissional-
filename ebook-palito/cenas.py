"""Cenários vetoriais (400x240) no estilo limpo e colorido, desenhados para este e-book."""
import random

INK = "#22223a"


def _crowd(seed, y0, y1, n=260, r=4.2):
    rnd = random.Random(seed)
    cols = ["#f87171", "#60a5fa", "#facc15", "#34d399", "#a78bfa", "#fb923c", "#f472b6", "#e5e7eb", "#22d3ee"]
    skins = ["#f6dcc4", "#e8b98f", "#c98d62", "#8d5a3b"]
    out = []
    for _ in range(n):
        x = rnd.uniform(0, 400); y = rnd.uniform(y0, y1)
        out.append(f'<rect x="{x - r:.1f}" y="{y:.1f}" width="{r * 2:.1f}" height="{r * 2.2:.1f}" fill="{rnd.choice(cols)}"/>'
                   f'<circle cx="{x:.1f}" cy="{y - r * .6:.1f}" r="{r * .9:.1f}" fill="{rnd.choice(skins)}"/>')
    return "".join(out)


def _window(x, y, w, h, sky="#bae6fd"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}" stroke="#fff" stroke-width="6"/>'
            f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="#fff" stroke-width="4"/>')


def fundo(tipo, seed=1):
    rnd = random.Random(seed)
    if tipo == "quarto":
        return ('<rect width="400" height="240" fill="#f3e8d8"/><rect y="170" width="400" height="70" fill="#d9b48a"/>'
                '<path d="M0 170 H400" stroke="#c49a6c" stroke-width="4"/>' + _window(250, 40, 90, 70) +
                '<rect x="20" y="120" width="120" height="50" rx="6" fill="#3b82f6"/><rect x="20" y="110" width="40" height="20" rx="6" fill="#fff"/>'
                '<rect x="14" y="96" width="12" height="78" fill="#7c4a2a"/><rect x="150" y="60" width="40" height="52" fill="#fde68a" stroke="#fff" stroke-width="4"/>'
                '<circle cx="170" cy="86" r="12" fill="#f97316"/>')
    if tipo == "sala":
        return ('<rect width="400" height="240" fill="#eef2e3"/><rect y="176" width="400" height="64" fill="#c9a37a"/>'
                '<rect x="20" y="90" width="150" height="70" rx="10" fill="#60a5fa"/><rect x="20" y="80" width="150" height="26" rx="10" fill="#3b82f6"/>'
                + _window(230, 40, 110, 80) + '<rect x="200" y="150" width="70" height="26" rx="4" fill="#7c4a2a"/>'
                '<circle cx="360" cy="150" r="16" fill="#22c55e"/><rect x="352" y="160" width="16" height="18" fill="#b45309"/>')
    if tipo == "escola":
        return ('<rect width="400" height="240" fill="#f1f5e8"/><rect y="180" width="400" height="60" fill="#d4b38c"/>'
                '<rect x="60" y="34" width="200" height="100" rx="4" fill="#1f5135" stroke="#a16207" stroke-width="7"/>'
                '<path d="M80 60 h90 M80 80 h130 M80 100 h70" stroke="#e5e7eb" stroke-width="4" opacity=".8"/>'
                '<text x="196" y="118" font-family="Inter" font-weight="800" font-size="18" fill="#e5e7eb">2+2</text>'
                + _window(300, 40, 70, 70) + '<rect x="40" y="170" width="90" height="12" fill="#b45309"/><rect x="250" y="170" width="90" height="12" fill="#b45309"/>')
    if tipo == "estadio":
        return ('<rect width="400" height="240" fill="#0f172a"/><path d="M0 40 L400 20 V120 H0 Z" fill="#1e293b"/>'
                + _crowd(seed, 30, 112, 360, 3.6) +
                '<rect y="116" width="400" height="8" fill="#facc15"/><rect y="124" width="400" height="116" fill="#16a34a"/>'
                '<path d="M0 150 H400 M0 190 H400" stroke="#15803d" stroke-width="20"/>'
                '<path d="M200 124 V240" stroke="#fff" stroke-width="3" opacity=".8"/><ellipse cx="200" cy="190" rx="60" ry="22" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/>'
                '<circle cx="40" cy="10" r="14" fill="#fef9c3"/><circle cx="360" cy="10" r="14" fill="#fef9c3"/>')
    if tipo == "campinho":
        return ('<rect width="400" height="240" fill="#bae6fd"/><circle cx="340" cy="40" r="22" fill="#fde047"/>'
                '<path d="M0 120 Q100 96 200 116 T400 110 V240 H0 Z" fill="#a3c46b"/><rect y="150" width="400" height="90" fill="#b58a5a"/>'
                '<path d="M40 150 V100 H110 V150" fill="none" stroke="#fff" stroke-width="5"/><path d="M290 150 V100 H360 V150" fill="none" stroke="#fff" stroke-width="5"/>'
                '<rect x="150" y="80" width="60" height="44" fill="#fca5a5"/><path d="M144 82 L180 60 L216 82 Z" fill="#b91c1c"/>')
    if tipo == "quartel":
        return ('<rect width="400" height="240" fill="#cfe7f5"/><rect y="150" width="400" height="90" fill="#c8b28a"/>'
                '<path d="M30 150 L80 100 L130 150 Z M250 150 L300 104 L350 150 Z" fill="#5b6b3a" stroke="#3f4a28" stroke-width="3"/>'
                '<path d="M190 150 V40" stroke="#94a3b8" stroke-width="5"/><rect x="192" y="40" width="54" height="34" fill="#16a34a"/>'
                '<path d="M219 46 L238 57 L219 68 L200 57 Z" fill="#facc15"/><circle cx="219" cy="57" r="6" fill="#1d4ed8"/>'
                '<rect x="0" y="140" width="400" height="10" fill="#a3a3a3" opacity=".5"/>')
    if tipo == "palacio":
        return ('<rect width="400" height="240" fill="#f5e6c8"/><rect y="186" width="400" height="54" fill="#e7d3a7"/>'
                + "".join(f'<rect x="{x}" y="30" width="26" height="160" fill="#fff7e6" stroke="#d6c39a" stroke-width="3"/>' for x in (30, 110, 264, 344)) +
                '<path d="M160 240 L180 120 H220 L240 240 Z" fill="#b91c1c"/><rect x="170" y="70" width="60" height="70" rx="8" fill="#7c2d12"/>'
                '<rect x="176" y="80" width="48" height="50" rx="6" fill="#b91c1c"/><path d="M180 70 l10 -16 10 16 10 -16 10 16" fill="#facc15"/>'
                '<path d="M0 20 Q100 40 200 20 Q300 40 400 20 V0 H0 Z" fill="#7c3aed"/>')
    if tipo == "autodromo":
        return ('<rect width="400" height="240" fill="#bfdbfe"/><rect y="60" width="400" height="50" fill="#64748b"/>'
                + _crowd(seed, 66, 104, 200, 3) +
                '<rect y="110" width="400" height="130" fill="#4ade80"/><path d="M0 150 H400 V220 H0 Z" fill="#374151"/>'
                '<path d="M0 185 H400" stroke="#fff" stroke-width="3" stroke-dasharray="18 14"/>'
                + "".join(f'<rect x="{x}" y="146" width="14" height="6" fill="{c}"/>' for x, c in zip(range(0, 400, 14), ["#ef4444", "#fff"] * 20)) +
                '<path d="M330 40 V150" stroke="#e5e7eb" stroke-width="4"/>'
                + "".join(f'<rect x="{332 + (i % 4) * 8}" y="{40 + (i // 4) * 8}" width="8" height="8" fill="{"#111" if (i + i // 4) % 2 else "#fff"}"/>' for i in range(16)))
    if tipo == "palco":
        return ('<rect width="400" height="240" fill="#1e1b4b"/>'
                '<path d="M60 0 L20 180 H100 Z M200 0 L160 180 H240 Z M340 0 L300 180 H380 Z" fill="#fde68a" opacity=".18"/>'
                '<path d="M0 0 H400 V30 Q300 50 200 30 Q100 50 0 30 Z" fill="#be123c"/>'
                '<rect y="170" width="400" height="70" fill="#312e81"/><rect y="166" width="400" height="8" fill="#a78bfa"/>'
                + _crowd(seed, 206, 236, 170, 4.4))
    if tipo == "cidade_noite":
        b = []
        for i in range(12):
            x = i * 36 - 6; h = rnd.randint(70, 170)
            b.append(f'<rect x="{x}" y="{200 - h}" width="34" height="{h}" fill="{rnd.choice(["#1e293b", "#273449", "#334155"])}"/>')
            for wy in range(200 - h + 10, 190, 16):
                for wx in (x + 6, x + 20):
                    if rnd.random() < .45:
                        b.append(f'<rect x="{wx}" y="{wy}" width="7" height="8" fill="#fde68a"/>')
        return ('<rect width="400" height="240" fill="#0b1026"/><circle cx="330" cy="46" r="24" fill="#fef9c3"/>'
                + "".join(f'<circle cx="{rnd.uniform(0, 400):.0f}" cy="{rnd.uniform(0, 110):.0f}" r="1.2" fill="#fff"/>' for _ in range(40))
                + "".join(b) + '<rect y="200" width="400" height="40" fill="#111827"/>')
    if tipo == "telhado":
        return (fundo("cidade_noite", seed) + '<rect y="190" width="400" height="50" fill="#475569"/><path d="M0 190 H400" stroke="#94a3b8" stroke-width="4"/>'
                '<rect x="300" y="150" width="40" height="40" fill="#64748b"/><circle cx="320" cy="150" r="14" fill="#94a3b8"/>')
    if tipo == "escritorio":
        return ('<rect width="400" height="240" fill="#e0e7ff"/><rect y="176" width="400" height="64" fill="#94a3b8"/>'
                + _window(30, 30, 120, 90, "#93c5fd") +
                '<rect x="200" y="140" width="170" height="12" fill="#7c4a2a"/><rect x="230" y="92" width="62" height="44" rx="3" fill="#1e293b"/>'
                '<path d="M238 104 h30 M238 114 h40 M238 124 h22" stroke="#22c55e" stroke-width="3"/><rect x="300" y="96" width="50" height="40" rx="3" fill="#1e293b"/>'
                '<path d="M306 126 l10 -10 8 6 10 -14 10 8" stroke="#f472b6" stroke-width="3" fill="none"/>')
    if tipo == "prisao":
        return ('<rect width="400" height="240" fill="#9ca3af"/><rect y="180" width="400" height="60" fill="#6b7280"/>'
                '<rect x="40" y="130" width="90" height="40" rx="4" fill="#e5e7eb"/>'
                + "".join(f'<rect x="{x}" y="0" width="9" height="240" fill="#334155"/>' for x in range(170, 400, 30))
                + '<rect x="170" y="70" width="230" height="8" fill="#334155"/>')
    if tipo == "delegacia":
        return ('<rect width="400" height="240" fill="#dbeafe"/><rect y="176" width="400" height="64" fill="#64748b"/>'
                '<rect x="40" y="40" width="130" height="90" fill="#fef3c7" stroke="#a16207" stroke-width="5"/>'
                + "".join(f'<rect x="{50 + (i % 4) * 30}" y="{50 + (i // 4) * 38}" width="22" height="28" fill="#fff" stroke="#94a3b8"/>' for i in range(8)) +
                '<path d="M60 64 L140 110 M80 100 L150 60" stroke="#ef4444" stroke-width="2"/>'
                '<rect x="220" y="140" width="150" height="12" fill="#7c4a2a"/><rect x="250" y="100" width="56" height="38" rx="3" fill="#1e293b"/>'
                '<rect x="330" y="30" width="44" height="44" rx="22" fill="#1e3a8a"/><path d="M352 40 l8 6 -3 10 h-10 l-3 -10 z" fill="#facc15"/>')
    if tipo == "hospital":
        return ('<rect width="400" height="240" fill="#ecfeff"/><rect y="180" width="400" height="60" fill="#a5f3fc"/>'
                '<rect x="40" y="120" width="140" height="50" rx="6" fill="#fff" stroke="#94a3b8" stroke-width="3"/>'
                '<rect x="300" y="40" width="60" height="60" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/><path d="M330 52 V88 M312 70 H348" stroke="#ef4444" stroke-width="10"/>')
    if tipo == "pista":
        return ('<rect width="400" height="240" fill="#bae6fd"/><path d="M0 70 H400 V118 H0 Z" fill="#64748b"/>' + _crowd(seed, 76, 114, 220, 3) +
                '<rect y="118" width="400" height="122" fill="#c2410c"/>'
                + "".join(f'<path d="M0 {y} H400" stroke="#fff" stroke-width="2"/>' for y in (140, 166, 192, 218)) +
                '<path d="M300 60 V170 M380 60 V170" stroke="#e5e7eb" stroke-width="5"/><path d="M296 112 H384" stroke="#facc15" stroke-width="5"/>'
                '<rect x="290" y="160" width="100" height="22" fill="#3b82f6"/>')
    if tipo == "rua":
        return ('<rect width="400" height="240" fill="#bae6fd"/><circle cx="60" cy="40" r="20" fill="#fde047"/>'
                '<rect x="20" y="80" width="100" height="100" fill="#fca5a5"/><path d="M10 84 L70 46 L130 84 Z" fill="#b91c1c"/>'
                '<rect x="150" y="96" width="90" height="84" fill="#fde68a"/><path d="M142 100 L195 66 L248 100 Z" fill="#a16207"/>'
                '<rect x="270" y="70" width="110" height="110" fill="#a5b4fc"/>' + _window(290, 86, 30, 30) + _window(334, 86, 30, 30) +
                '<rect y="180" width="400" height="60" fill="#6b7280"/><path d="M0 210 H400" stroke="#fff" stroke-width="3" stroke-dasharray="20 16"/>')
    if tipo == "ringue":
        return ('<rect width="400" height="240" fill="#111827"/>' + _crowd(seed, 40, 120, 260, 3.6) +
                '<path d="M20 120 H380 L400 240 H0 Z" fill="#1d4ed8"/><path d="M30 120 V180 M370 120 V180" stroke="#e5e7eb" stroke-width="6"/>'
                '<path d="M30 130 H370 M30 150 H370 M30 170 H370" stroke="#ef4444" stroke-width="3"/>')
    if tipo == "espaco":
        return ('<rect width="400" height="240" fill="#0b1026"/>' + "".join(f'<circle cx="{rnd.uniform(0, 400):.0f}" cy="{rnd.uniform(0, 240):.0f}" r="{rnd.choice([1, 1.5, 2])}" fill="#fff"/>' for _ in range(70))
                + '<circle cx="330" cy="200" r="110" fill="#2563eb"/><path d="M250 150 Q300 130 340 160 T420 150" fill="#22c55e" opacity=".8"/>')
    if tipo == "laboratorio":
        return ('<rect width="400" height="240" fill="#e0f2fe"/><rect y="170" width="400" height="70" fill="#cbd5e1"/>'
                '<rect x="200" y="130" width="180" height="40" fill="#e2e8f0" stroke="#94a3b8" stroke-width="3"/>'
                '<path d="M230 130 V100 h14 V130 M280 130 l-10 -30 h24 l-10 30" fill="#a7f3d0" stroke="#0f766e" stroke-width="3"/>'
                '<rect x="30" y="40" width="120" height="80" rx="6" fill="#1e293b"/><path d="M44 60 h70 M44 76 h50 M44 92 h86" stroke="#22d3ee" stroke-width="4"/>')
    if tipo == "festa":
        return ('<rect width="400" height="240" fill="#fde68a"/><rect y="180" width="400" height="60" fill="#f59e0b"/>'
                + "".join(f'<path d="M{x} 0 L{x + 20} 34 L{x + 40} 0" fill="{c}"/>' for x, c in zip(range(0, 400, 40), ["#ef4444", "#3b82f6", "#22c55e", "#a855f7"] * 3)) +
                '<rect x="150" y="120" width="100" height="60" rx="6" fill="#fff"/><rect x="168" y="96" width="64" height="26" rx="4" fill="#f472b6"/><path d="M200 82 V96" stroke="#ef4444" stroke-width="4"/>')
    if tipo == "tribunal":
        return ('<rect width="400" height="240" fill="#f5efe0"/><rect y="180" width="400" height="60" fill="#a16207"/>'
                '<rect x="120" y="90" width="160" height="90" fill="#7c2d12"/><rect x="110" y="84" width="180" height="12" fill="#92400e"/>'
                '<circle cx="200" cy="48" r="28" fill="#facc15" opacity=".6"/><path d="M200 30 V66 M184 44 H216" stroke="#7c2d12" stroke-width="4"/>')
    if tipo == "fim":
        return ('<rect width="400" height="240" fill="#e9d5ff"/><path d="M0 170 Q200 140 400 170 V240 H0 Z" fill="#a3e635"/>'
                '<circle cx="320" cy="60" r="34" fill="#fde68a"/>')
    return f'<rect width="400" height="240" fill="#e5e7eb"/>'
