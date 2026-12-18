"""Personagens "palito" em SVG vetorial, criados para este e-book.

boneco(**spec) devolve um <svg>. Principais opções:
  pele, cabelo, cor_cabelo, expr ("feliz", "neutro", "triste", "surpreso", "serio", "bravo"),
  bracos ("baixo", "acena", "vitoria", "cintura", "aponta"), fase ("bebe", "crianca", "adulto", "idoso"),
  camisa, calca, sapato, roupa (estilo especial), numero, cor2, chapeu, acessorio, olhos ("oculos", "escuros", "mascara").
"""

INK = "#22223a"
PELES = {"clara": "#f6dcc4", "media": "#e8b98f", "morena": "#c98d62", "escura": "#8d5a3b"}
CABELO = {"preto": "#26211f", "castanho": "#6b4226", "loiro": "#ecc75a", "ruivo": "#cf5a24", "cinza": "#b9bcc5",
          "branco": "#eef0f4", "rosa": "#f472b6", "azul": "#3b82f6", "verde": "#22c55e", "roxo": "#8b5cf6"}


def _darker(hexc, f=0.78):
    hexc = hexc.lstrip("#")
    r, g, b = (int(hexc[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def _hair(style, c, back=False):
    s = f'fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if back:
        if style == "longo":
            return f'<path d="M50 74 Q46 128 62 150 L138 150 Q154 128 150 74 Z" {s}/>'
        if style == "rabo":
            return f'<path d="M140 52 Q176 60 168 112 Q160 96 146 90 Z" {s}/>'
        if style == "crespo":
            return f'<circle cx="100" cy="58" r="62" {s}/>'
        if style == "trancas":
            return (f'<path d="M58 80 Q48 120 56 150" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
                    f'<path d="M142 80 Q152 120 144 150" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>')
        return ""
    if style == "careca":
        return ""
    if style == "curto":
        return f'<path d="M50 70 Q50 20 100 18 Q150 20 150 70 Q138 46 100 44 Q62 46 50 70 Z" {s}/>'
    if style == "franja":
        return f'<path d="M48 78 Q46 18 100 18 Q154 18 152 78 Q150 56 140 50 Q120 62 100 56 Q80 62 60 50 Q50 58 48 78 Z" {s}/>'
    if style == "longo":
        return f'<path d="M48 84 Q44 18 100 18 Q156 18 152 84 Q146 54 128 44 Q104 58 70 46 Q54 58 48 84 Z" {s}/>'
    if style == "rabo":
        return f'<path d="M50 70 Q50 20 100 18 Q150 20 150 70 Q140 42 100 42 Q62 44 50 70 Z" {s}/>'
    if style == "crespo":
        return f'<path d="M46 72 Q36 30 70 16 Q100 2 130 16 Q164 30 154 72 Q140 44 100 44 Q60 44 46 72 Z" {s}/>'
    if style == "espetado":
        return (f'<path d="M50 70 L54 40 L64 50 L70 20 L84 40 L94 12 L106 38 L118 14 L128 40 L138 24 L144 50 L150 70 '
                f'Q138 48 100 46 Q62 48 50 70 Z" {s}/>')
    if style == "moicano":
        return f'<path d="M88 46 L92 6 L100 20 L106 4 L112 22 L116 46 Z" {s}/>'
    if style == "lateral":
        return f'<path d="M50 72 Q48 22 104 18 Q150 20 152 66 Q120 40 76 56 Q58 60 50 72 Z" {s}/>'
    if style == "trancas":
        return f'<path d="M48 76 Q46 18 100 18 Q154 18 152 76 Q140 46 100 44 Q60 46 48 76 Z" {s}/>'
    return ""


def _face(expr, olhos, fase):
    out = []
    ey = 78
    if olhos == "escuros":
        out.append(f'<path d="M64 70 H96 Q96 92 80 92 Q64 92 64 70 Z M104 70 H136 Q136 92 120 92 Q104 92 104 70 Z" fill="{INK}"/>'
                   f'<path d="M96 74 H104" stroke="{INK}" stroke-width="4"/><path d="M70 74 L78 74" stroke="#fff" stroke-width="3" opacity=".5"/>')
    elif olhos == "mascara":
        out.append(f'<path d="M56 66 Q100 56 144 66 L142 90 Q100 82 58 90 Z" fill="var(--mask,#ef4444)" stroke="{INK}" stroke-width="3"/>'
                   f'<ellipse cx="82" cy="{ey}" rx="7" ry="5" fill="#fff"/><ellipse cx="118" cy="{ey}" rx="7" ry="5" fill="#fff"/>'
                   f'<circle cx="82" cy="{ey}" r="3" fill="{INK}"/><circle cx="118" cy="{ey}" r="3" fill="{INK}"/>')
    else:
        ry = 8 if expr != "surpreso" else 10
        if expr in ("serio", "bravo"):
            out.append(f'<ellipse cx="82" cy="{ey}" rx="5.5" ry="{ry - 1}" fill="{INK}"/><ellipse cx="118" cy="{ey}" rx="5.5" ry="{ry - 1}" fill="{INK}"/>')
            if expr == "bravo":
                out.append(f'<path d="M70 64 L92 70 M130 64 L108 70" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
            else:
                out.append(f'<path d="M72 66 L92 66 M108 66 L128 66" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
        elif expr == "feliz" and fase == "bebe":
            out.append(f'<path d="M74 80 Q82 72 90 80 M110 80 Q118 72 126 80" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        else:
            out.append(f'<ellipse cx="82" cy="{ey}" rx="6" ry="{ry}" fill="{INK}"/><ellipse cx="118" cy="{ey}" rx="6" ry="{ry}" fill="{INK}"/>'
                       f'<circle cx="84" cy="{ey - 3}" r="2.2" fill="#fff"/><circle cx="120" cy="{ey - 3}" r="2.2" fill="#fff"/>')
            if expr == "triste":
                out.append(f'<path d="M70 64 L90 60 M130 64 L110 60" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
                           f'<path d="M126 90 q-3 8 0 10 q3 -2 0 -10" fill="#7dd3fc"/>')
        if olhos == "oculos":
            out.append(f'<circle cx="82" cy="{ey}" r="15" fill="none" stroke="{INK}" stroke-width="3.5"/>'
                       f'<circle cx="118" cy="{ey}" r="15" fill="none" stroke="{INK}" stroke-width="3.5"/>'
                       f'<path d="M97 {ey} H103" stroke="{INK}" stroke-width="3.5"/>')
    # boca
    if expr in ("feliz",):
        out.append(f'<path d="M88 100 Q100 112 112 100" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    elif expr == "surpreso":
        out.append(f'<ellipse cx="100" cy="104" rx="6" ry="8" fill="{INK}"/>')
    elif expr == "triste":
        out.append(f'<path d="M90 108 Q100 100 110 108" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    elif expr in ("serio", "bravo"):
        out.append(f'<path d="M92 104 H108" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M92 102 Q100 108 108 102" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    if fase == "bebe":
        out.append('<ellipse cx="68" cy="94" rx="7" ry="4" fill="#f5a3a3" opacity=".7"/><ellipse cx="132" cy="94" rx="7" ry="4" fill="#f5a3a3" opacity=".7"/>')
    if fase == "idoso":
        out.append(f'<path d="M66 96 q6 4 10 0 M124 96 q6 4 10 0" fill="none" stroke="{_darker("#c98d62")}" stroke-width="2" opacity=".6"/>')
    return "".join(out)


def _hat(chapeu, cor, cor2):
    s = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    if chapeu == "bone":
        return f'<path d="M52 62 Q54 20 100 20 Q146 20 148 62 Z" fill="{cor}" {s}/><path d="M120 58 Q160 56 172 66 L146 66 Z" fill="{cor}" {s}/>'
    if chapeu == "capacete_militar":
        return (f'<path d="M44 70 Q44 12 100 12 Q156 12 156 70 Z" fill="#5b6b3a" {s}/>'
                f'<circle cx="80" cy="34" r="6" fill="#455229"/><circle cx="116" cy="44" r="8" fill="#455229"/><circle cx="132" cy="28" r="5" fill="#7c8a55"/>'
                f'<path d="M44 70 H156" {s}/>')
    if chapeu == "boina":
        return f'<path d="M46 56 Q50 18 104 18 Q158 22 152 50 Q140 60 46 56 Z" fill="{cor}" {s}/><circle cx="72" cy="46" r="7" fill="#facc15" {s}/>'
    if chapeu == "quepe":
        return (f'<path d="M52 52 Q56 14 100 14 Q144 14 148 52 Z" fill="{cor}" {s}/><rect x="50" y="48" width="100" height="10" rx="3" fill="{INK}"/>'
                f'<path d="M64 58 Q100 72 136 58" fill="{INK}"/><circle cx="100" cy="32" r="7" fill="#facc15" {s}/>')
    if chapeu == "coroa":
        return f'<path d="M58 44 L62 6 L80 26 L100 2 L120 26 L138 6 L142 44 Z" fill="#facc15" {s}/><circle cx="100" cy="30" r="6" fill="#ef4444"/><circle cx="74" cy="34" r="4" fill="#3b82f6"/><circle cx="126" cy="34" r="4" fill="#22c55e"/>'
    if chapeu == "chef":
        return f'<path d="M62 48 Q50 10 76 14 Q84 -6 104 6 Q126 -6 132 16 Q156 14 140 48 Z" fill="#fff" {s}/><rect x="62" y="44" width="78" height="12" rx="3" fill="#fff" {s}/>'
    if chapeu == "capacete_piloto":
        return (f'<path d="M40 96 Q34 14 100 12 Q166 14 160 96 Q150 112 100 112 Q50 112 40 96 Z" fill="{cor}" {s}/>'
                f'<path d="M56 62 Q100 50 144 62 L142 92 Q100 100 58 92 Z" fill="#1e293b" {s}/>'
                f'<path d="M64 66 Q90 60 112 64" stroke="#93c5fd" stroke-width="4" fill="none" opacity=".7"/>'
                f'<path d="M48 40 Q100 24 152 40" stroke="{cor2}" stroke-width="7" fill="none"/>')
    if chapeu == "capacete_bombeiro":
        return f'<path d="M42 62 Q46 14 100 14 Q154 14 158 62 Z" fill="#dc2626" {s}/><path d="M30 62 H170 Q160 72 100 72 Q40 72 30 62 Z" fill="#dc2626" {s}/><path d="M88 22 H112 V52 H88 Z" fill="#facc15" {s}/>'
    if chapeu == "fedora":
        return f'<path d="M58 52 Q60 10 100 10 Q140 10 142 52 Z" fill="{cor}" {s}/><path d="M36 54 Q100 40 164 54 Q100 70 36 54 Z" fill="{cor}" {s}/><rect x="60" y="40" width="80" height="8" fill="{cor2}"/>'
    if chapeu == "faixa":
        return f'<path d="M48 54 Q100 40 152 54 L152 64 Q100 52 48 64 Z" fill="{cor}" {s}/><path d="M150 58 L170 50 L166 70 Z" fill="{cor}" {s}/>'
    if chapeu == "fone":
        return (f'<path d="M50 74 Q50 10 100 10 Q150 10 150 74" fill="none" stroke="{INK}" stroke-width="7"/>'
                f'<rect x="38" y="64" width="18" height="30" rx="8" fill="{cor}" {s}/><rect x="144" y="64" width="18" height="30" rx="8" fill="{cor}" {s}/>')
    if chapeu == "astronauta":
        return f'<circle cx="100" cy="74" r="70" fill="#dbeafe" fill-opacity=".35" stroke="#e2e8f0" stroke-width="8"/><path d="M60 40 Q80 20 104 22" stroke="#fff" stroke-width="6" fill="none" opacity=".8"/>'
    if chapeu == "formatura":
        return f'<path d="M30 30 L100 8 L170 30 L100 52 Z" fill="{INK}"/><rect x="70" y="36" width="60" height="18" fill="{INK}"/><path d="M160 32 V64" stroke="#facc15" stroke-width="4"/>'
    if chapeu == "toca":
        return f'<path d="M50 70 Q48 14 100 14 Q152 14 150 70 Z" fill="{cor}" {s}/><path d="M50 70 Q100 56 150 70" stroke="{cor2}" stroke-width="8" fill="none"/>'
    return ""


def _arms(bracos, manga, mao):
    s = f'stroke="{INK}" stroke-width="3"'
    # ombros em (74,140) e (126,140)
    if bracos == "acena":
        L = "M74 140 L54 196"; R = "M126 140 L156 96"; hl = (52, 202); hr = (160, 90)
    elif bracos == "vitoria":
        L = "M74 140 L44 92"; R = "M126 140 L156 92"; hl = (40, 86); hr = (160, 86)
    elif bracos == "cintura":
        L = "M74 140 L48 168 L72 186"; R = "M126 140 L152 168 L128 186"; hl = (74, 186); hr = (126, 186)
    elif bracos == "aponta":
        L = "M74 140 L54 196"; R = "M126 140 L176 134"; hl = (52, 202); hr = (182, 133)
    elif bracos == "cruza":
        L = "M74 140 L112 168"; R = "M126 140 L88 172"; hl = (114, 168); hr = (86, 172)
    else:
        L = "M74 140 L58 198"; R = "M126 140 L142 198"; hl = (56, 204); hr = (144, 204)
    out = (f'<path d="{L}" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
           f'<path d="{L}" stroke="{manga}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
           f'<path d="{R}" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
           f'<path d="{R}" stroke="{manga}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    out += f'<circle cx="{hl[0]}" cy="{hl[1]}" r="9" fill="{mao}" {s}/><circle cx="{hr[0]}" cy="{hr[1]}" r="9" fill="{mao}" {s}/>'
    return out


def _torso(roupa, camisa, cor2, numero):
    s = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    base = f'<path d="M70 130 Q72 122 86 122 H114 Q128 122 130 130 L134 212 H66 Z" fill="{camisa}" {s}/>'
    extra = ""
    if roupa == "time":
        extra = (f'<path d="M86 122 L100 138 L114 122" fill="none" stroke="{cor2}" stroke-width="5"/>'
                 f'<path d="M70 150 H130" stroke="{cor2}" stroke-width="6" opacity=".9"/>'
                 f'<text x="100" y="192" font-family="Inter,Arial" font-weight="900" font-size="34" text-anchor="middle" fill="{cor2}" stroke="{INK}" stroke-width="1.5">{numero or 10}</text>')
    elif roupa == "militar":
        extra = (f'<circle cx="82" cy="150" r="7" fill="#455229"/><circle cx="114" cy="170" r="9" fill="#455229"/><circle cx="96" cy="196" r="6" fill="#7c8a55"/>'
                 f'<circle cx="122" cy="140" r="5" fill="#7c8a55"/><rect x="66" y="196" width="68" height="8" fill="#3f3a24"/>'
                 f'<rect x="80" y="140" width="14" height="10" rx="2" fill="#facc15" {s}/>'
                 + (f'<path d="M106 138 h16 M106 144 h16" stroke="#facc15" stroke-width="3"/>' if cor2 == "general" else ""))
    elif roupa == "terno":
        extra = (f'<path d="M86 122 L100 160 L114 122 Z" fill="#fff" {s}/>'
                 f'<path d="M96 132 L104 132 L106 168 L100 176 L94 168 Z" fill="{cor2}" {s}/>'
                 f'<path d="M86 122 L94 170 L70 150 M114 122 L106 170 L130 150" fill="none" {s}/>')
    elif roupa == "jaleco":
        extra = (f'<path d="M70 130 Q72 122 86 122 L96 212 H66 Z M130 130 Q128 122 114 122 L104 212 H134 Z" fill="#fff" {s}/>'
                 f'<rect x="108" y="160" width="14" height="10" fill="none" stroke="#94a3b8" stroke-width="2"/>')
    elif roupa == "heroi":
        extra = (f'<circle cx="100" cy="162" r="18" fill="#facc15" {s}/>'
                 f'<path d="M100 148 C92 148 88 156 92 164 L100 176 L108 164 C112 156 108 148 100 148 Z" fill="{cor2}" {s}/>'
                 f'<rect x="66" y="196" width="68" height="9" fill="#facc15" {s}/>')
    elif roupa == "policia":
        extra = (f'<path d="M86 122 L100 136 L114 122" fill="none" {s}/><path d="M112 146 l6 -4 6 4 -1 8 -5 4 -5 -4 z" fill="#facc15" {s}/>'
                 f'<rect x="66" y="196" width="68" height="8" fill="{INK}"/><rect x="76" y="150" width="14" height="4" fill="{INK}"/>')
    elif roupa == "piloto":
        extra = (f'<path d="M84 122 L100 212 M116 122 L100 212" stroke="{cor2}" stroke-width="7"/>'
                 f'<rect x="74" y="150" width="18" height="10" rx="2" fill="#fff" {s}/><rect x="108" y="170" width="18" height="10" rx="2" fill="#fff" {s}/>')
    elif roupa == "real":
        extra = (f'<path d="M70 130 Q60 170 54 214 H66 L70 130 M130 130 Q140 170 146 214 H134 L130 130" fill="#b91c1c" {s}/>'
                 f'<path d="M78 126 L122 190" stroke="#facc15" stroke-width="9"/><circle cx="92" cy="146" r="6" fill="#facc15" {s}/>')
    elif roupa == "rock":
        extra = (f'<path d="M86 122 L94 160 L76 212 M114 122 L106 160 L124 212" fill="none" stroke="#111827" stroke-width="10"/>'
                 f'<path d="M94 164 l6 -12 6 12 -6 -4 z" fill="{cor2}"/><circle cx="100" cy="186" r="4" fill="{cor2}"/>')
    elif roupa == "atleta":
        extra = (f'<path d="M84 122 Q100 150 116 122" fill="{PELES["media"]}" opacity="0"/>'
                 f'<rect x="84" y="150" width="32" height="24" rx="3" fill="#fff" {s}/>'
                 f'<text x="100" y="168" font-family="Inter,Arial" font-weight="900" font-size="15" text-anchor="middle" fill="{INK}">{numero or 7}</text>'
                 f'<path d="M70 136 H130" stroke="{cor2}" stroke-width="6"/>')
    elif roupa == "moletom":
        extra = (f'<path d="M84 124 Q100 146 116 124" fill="none" {s}/><path d="M94 132 V150 M106 132 V150" stroke="{cor2}" stroke-width="3"/>'
                 f'<rect x="82" y="176" width="36" height="16" rx="5" fill="none" {s}/>')
    elif roupa == "bombeiro":
        extra = f'<path d="M66 176 H134 M66 192 H134" stroke="#facc15" stroke-width="7"/><path d="M100 122 V212" {s}/>'
    elif roupa == "chef":
        extra = (f'<circle cx="92" cy="146" r="3.5" fill="{INK}"/><circle cx="108" cy="146" r="3.5" fill="{INK}"/>'
                 f'<circle cx="92" cy="168" r="3.5" fill="{INK}"/><circle cx="108" cy="168" r="3.5" fill="{INK}"/><path d="M86 122 L100 134 L114 122" fill="{cor2}" {s}/>')
    elif roupa == "astronauta":
        extra = (f'<rect x="84" y="148" width="32" height="22" rx="4" fill="#cbd5e1" {s}/><circle cx="92" cy="159" r="3" fill="#ef4444"/>'
                 f'<circle cx="102" cy="159" r="3" fill="#22c55e"/><circle cx="112" cy="159" r="3" fill="#3b82f6"/>')
    elif roupa == "preto":
        extra = f'<path d="M86 122 L100 150 L114 122" fill="#f8fafc" {s}/><path d="M86 122 L96 176 M114 122 L104 176" fill="none" {s}/>'
    elif roupa == "macacao":
        extra = f'<rect x="80" y="150" width="40" height="30" rx="4" fill="{cor2}" {s}/><path d="M84 122 L84 150 M116 122 L116 150" stroke="{cor2}" stroke-width="6"/>'
    elif roupa == "luta":
        extra = f'<path d="M70 196 H130" stroke="{cor2}" stroke-width="10"/>'
    return base + extra


def boneco(pele="media", cabelo="curto", cor_cabelo="preto", expr="feliz", bracos="baixo", fase="adulto",
           camisa="#3b82f6", calca="#334155", sapato="#22223a", roupa=None, numero=None, cor2="#ffffff",
           chapeu=None, cor_chapeu="#ef4444", cor_chapeu2="#ffffff", olhos=None, capa=None, luvas=None,
           acessorio=None, w=150, mask="#ef4444"):
    sk = PELES.get(pele, pele)
    hc = CABELO.get(cor_cabelo, cor_cabelo)
    if fase == "idoso" and cor_cabelo not in ("branco",):
        hc = CABELO["cinza"]
    manga = camisa
    if roupa == "luta":
        manga = sk
    if roupa == "jaleco":
        manga = "#ffffff"
    if roupa == "real":
        manga = camisa
    mao = luvas or sk
    parts = []
    # capa (atrás de tudo)
    if capa:
        parts.append(f'<path d="M74 132 Q60 200 44 272 Q100 286 156 272 Q140 200 126 132 Z" fill="{capa}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    parts.append(_hair(cabelo, hc, back=True) if fase != "bebe" else "")
    if fase == "bebe":
        # corpo de bebê (macacão)
        parts.append(f'<path d="M72 132 Q100 118 128 132 L136 226 Q100 240 64 226 Z" fill="{camisa}" stroke="{INK}" stroke-width="3"/>')
        parts.append(f'<path d="M78 140 L62 180 M122 140 L138 180" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>'
                     f'<path d="M78 140 L62 180 M122 140 L138 180" stroke="{camisa}" stroke-width="9" stroke-linecap="round"/>'
                     f'<circle cx="60" cy="184" r="8" fill="{sk}" stroke="{INK}" stroke-width="3"/><circle cx="140" cy="184" r="8" fill="{sk}" stroke="{INK}" stroke-width="3"/>')
        parts.append(f'<ellipse cx="84" cy="236" rx="12" ry="8" fill="{sk}" stroke="{INK}" stroke-width="3"/><ellipse cx="116" cy="236" rx="12" ry="8" fill="{sk}" stroke="{INK}" stroke-width="3"/>')
    else:
        leg_top, leg_bot = (210, 262) if fase == "crianca" else (210, 276)
        parts.append(f'<path d="M84 {leg_top} V{leg_bot} M116 {leg_top} V{leg_bot}" stroke="{INK}" stroke-width="19" stroke-linecap="round"/>'
                     f'<path d="M84 {leg_top} V{leg_bot} M116 {leg_top} V{leg_bot}" stroke="{calca}" stroke-width="13" stroke-linecap="round"/>')
        if roupa in ("luta", "atleta"):
            parts.append(f'<path d="M84 238 V{leg_bot} M116 238 V{leg_bot}" stroke="{sk}" stroke-width="13" stroke-linecap="round"/>')
        parts.append(f'<path d="M70 {leg_bot + 6} Q72 {leg_bot - 6} 90 {leg_bot - 4} L92 {leg_bot + 8} Z M130 {leg_bot + 6} Q128 {leg_bot - 6} 110 {leg_bot - 4} L108 {leg_bot + 8} Z" '
                     f'fill="{sapato}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        parts.append(_torso(roupa, camisa, cor2, numero))
        parts.append(_arms(bracos, manga, mao))
        if acessorio == "gravata_borboleta":
            parts.append(f'<path d="M90 126 L100 132 L110 126 L110 138 L100 132 L90 138 Z" fill="#ef4444" stroke="{INK}" stroke-width="2"/>')
        if acessorio == "medalha":
            parts.append(f'<path d="M88 124 L100 150 L112 124" fill="none" stroke="#ef4444" stroke-width="5"/><circle cx="100" cy="156" r="9" fill="#facc15" stroke="{INK}" stroke-width="3"/>')
        if acessorio == "bola":
            parts.append(f'<circle cx="160" cy="212" r="14" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M160 204 l6 5 -2 7 h-8 l-2 -7 z" fill="{INK}"/>')
        if acessorio == "microfone":
            hx, hy = (160, 90) if bracos == "acena" else (144, 204)
            parts.append(f'<rect x="{hx - 4}" y="{hy - 26}" width="8" height="22" rx="3" fill="{INK}"/><circle cx="{hx}" cy="{hy - 30}" r="9" fill="#94a3b8" stroke="{INK}" stroke-width="3"/>')
        if acessorio == "guitarra":
            parts.append(f'<path d="M62 188 Q70 168 92 176 Q100 160 116 172 Q124 196 100 204 Q84 214 66 204 Z" fill="#ef4444" stroke="{INK}" stroke-width="3"/>'
                         f'<path d="M110 176 L170 120" stroke="{INK}" stroke-width="7"/><circle cx="86" cy="190" r="5" fill="{INK}"/>')
        if acessorio == "pasta":
            parts.append(f'<rect x="130" y="204" width="30" height="22" rx="3" fill="#7c2d12" stroke="{INK}" stroke-width="3"/><path d="M138 204 v-5 h14 v5" fill="none" stroke="{INK}" stroke-width="3"/>')
        if acessorio == "bengala":
            parts.append(f'<path d="M146 200 V276 M146 200 q0 -10 -10 -10" fill="none" stroke="#7c2d12" stroke-width="6" stroke-linecap="round"/>')
        if acessorio == "notebook":
            parts.append(f'<path d="M64 196 H136 L130 178 H70 Z" fill="#cbd5e1" stroke="{INK}" stroke-width="3"/><rect x="72" y="150" width="56" height="30" rx="3" fill="#1e293b" stroke="{INK}" stroke-width="3"/>'
                         f'<path d="M80 160 h20 M80 168 h30" stroke="#22c55e" stroke-width="3"/>')
        if acessorio == "trofeu":
            parts.append(f'<path d="M146 56 H178 V70 Q178 92 162 94 Q146 92 146 70 Z" fill="#facc15" stroke="{INK}" stroke-width="3"/><path d="M156 94 h12 v8 h6 v6 h-24 v-6 h6 z" fill="#facc15" stroke="{INK}" stroke-width="3"/>')
        if acessorio == "escudo":
            parts.append(f'<path d="M30 160 Q48 150 66 160 Q66 196 48 210 Q30 196 30 160 Z" fill="#94a3b8" stroke="{INK}" stroke-width="3"/>')
    # cabeça
    hr = 56 if fase in ("bebe", "crianca") else 54
    parts.append(f'<circle cx="100" cy="76" r="{hr}" fill="{sk}" stroke="{INK}" stroke-width="3.5"/>')
    parts.append(f'<ellipse cx="46" cy="82" rx="7" ry="10" fill="{sk}" stroke="{INK}" stroke-width="3"/><ellipse cx="154" cy="82" rx="7" ry="10" fill="{sk}" stroke="{INK}" stroke-width="3"/>')
    if fase == "bebe":
        parts.append(f'<path d="M98 26 q6 -12 12 -4" fill="none" stroke="{hc}" stroke-width="5" stroke-linecap="round"/>')
    else:
        parts.append(_hair(cabelo, hc))
    parts.append(f'<g style="--mask:{mask}">' + _face(expr, olhos, fase) + "</g>")
    if fase != "bebe":
        parts.append(_hat(chapeu, cor_chapeu, cor_chapeu2))
    h = w * 1.5
    return (f'<svg class="bn" xmlns="http://www.w3.org/2000/svg" viewBox="0 -14 200 300" width="{w}" height="{h:.0f}">'
            + "".join(parts) + "</svg>")
