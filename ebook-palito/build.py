#!/usr/bin/env python3
"""Gera o e-book de vidas simuladas com personagens "palito".

Uso: python3 ebook-palito/build.py  ->  ebook-palito/dist/Tentando-Ter-Vidas-Impossiveis.pdf

Vidas em conteudo/*.txt: cabeçalho "chave: valor", linha "---", corpo:
  # FASE                      divisória
  @12 texto                   registro na idade 12
  & cena | pessoa k=v ... | hud: A ; B | card: TÍTULO ; texto     cena ilustrada
      pessoa = eu | eu_crianca | nome do elenco ;  k=v: x (0-100), s (escala), expr, bracos, fase, diz="fala", virar=1
  - Nome: fala                fala de personagem
  ! T | t   evento   !! T | t   azar   + T | t   conquista   % T | t   você sabia (fato real)
  ? Pergunta | opção | *escolhida | opção
  > texto   comentário do jogador        $ T | f s i a   barras        ~ texto   passagem de tempo
  = texto   lição final                  texto   narração
"""
import html
import os
import re
import shlex
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bonecos  # noqa: E402
import cenas  # noqa: E402

CONT = os.path.join(HERE, "conteudo")
DIST = os.path.join(HERE, "dist")
PDF_NAME = "Tentando-Ter-Vidas-Impossiveis.pdf"
TITULO = "Tentando Ter Vidas Impossíveis"
NOSIZE = ' width="100" height="150"'
STAT = [("😊 Felicidade", "#22c55e"), ("❤️ Saúde", "#ef4444"), ("🧠 Inteligência", "#3b82f6"), ("✨ Aparência", "#f59e0b")]


def esc(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"_(.+?)_", r"<em>\1</em>", s)


def marker(mid):
    return f'<span style="font-size:2px;color:#fbf7f0;position:absolute">@@{mid}@@</span>'


def parse_spec(spec):
    kw = {}
    for part in shlex.split(spec or ""):
        if "=" in part:
            k, v = part.split("=", 1)
            kw[k] = int(v) if k == "numero" and v.isdigit() else (None if v in ("", "none") else v)
    return kw


def bars(vals):
    return '<div class="bars">' + "".join(
        f'<div class="bar"><span>{lab}</span><div class="tr"><i style="width:{v}%;background:{col}"></i></div><span class="v">{v}%</span></div>'
        for (lab, col), v in zip(STAT, vals)) + "</div>"


class Vida:
    def __init__(self, text):
        head, self.body = text.split("\n---\n", 1)
        self.m = {}
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            self.m[k.strip()] = v.strip()
        self.eu = parse_spec(self.m["eu"])
        self.elenco = {k[7:]: parse_spec(v) for k, v in self.m.items() if k.startswith("elenco_")}

    def pessoa(self, nome):
        if nome == "eu":
            return dict(self.eu)
        if nome.startswith("eu_"):
            fase = nome[3:]
            base = dict(self.eu)
            for k in ("roupa", "chapeu", "acessorio", "capa", "olhos", "luvas", "numero"):
                base.pop(k, None)
            base.update(parse_spec(self.m.get("eu_" + fase, "")))
            base["fase"] = {"crianca": "crianca", "jovem": "adulto", "bebe": "bebe", "idoso": "idoso"}.get(fase, "adulto")
            return base
        return dict(self.elenco.get(nome, {}))


def cena(v, spec, big=False):
    segs = [s.strip() for s in spec.split("|")]
    tipo = segs[0].split()
    bg = cenas.fundo(tipo[0], int(tipo[1]) if len(tipo) > 1 else hash(spec) % 97)
    pessoas, hud, card = [], [], None
    for seg in segs[1:]:
        if seg.startswith("hud:"):
            hud = [x.strip() for x in seg[4:].split(";") if x.strip()]
        elif seg.startswith("card:"):
            t, _, s = seg[5:].partition(";")
            card = (t.strip(), s.strip())
        elif seg:
            nome, _, rest = seg.partition(" ")
            kw = v.pessoa(nome)
            opts = parse_spec(rest)
            x = float(opts.pop("x", 50)); s = float(opts.pop("s", 1)); diz = opts.pop("diz", None); virar = opts.pop("virar", None)
            kw.update(opts)
            pessoas.append((kw, x, s, diz, virar))
    out = [f'<figure class="cena{" big" if big else ""}"><svg class="bg" viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice">{bg}</svg>']
    for kw, x, s, diz, virar in pessoas:
        w = 31 * s
        flip = ' style="transform:scaleX(-1)"' if virar else ""
        svg = bonecos.boneco(w=100, **kw).replace(NOSIZE, "")
        out.append(f'<div class="p" style="left:{x - w / 2:.1f}%;width:{w:.1f}%"><div{flip}>{svg}</div>'
                   + (f'<div class="fala">{esc(diz)}</div>' if diz else "") + "</div>")
    if hud:
        out.append('<div class="hud">' + "".join(f"<span>{esc(h)}</span>" for h in hud) + "</div>")
    if card:
        out.append(f'<div class="card"><b>{esc(card[0])}</b>{esc(card[1])}</div>')
    out.append("</figure>")
    return "".join(out)


def opener(v):
    m = v.m
    n = m["numero"]
    eu = dict(v.eu, bracos=m.get("pose_capa", v.eu.get("bracos", "cintura")))
    eu_spec = " ".join(f"{k}={shlex.quote(str(val))}" for k, val in eu.items() if val is not None)
    extra = m.get("elenco_capa", "").strip()
    sc = cena(v, f"{m['cena_capa']} | eu x={m.get('x_capa', 50)} s=1.18 {eu_spec}" + (f" | {extra}" if extra else ""), big=True)
    return f"""
<section class="full opener" style="--c1:{m['cor1']};--c2:{m['cor2']}">
 {marker('V' + n)}
 <div class="top"><span>VIDA #{n}</span><span>{esc(m['rotulo'])}</span></div>
 <div class="sc">{sc}</div>
 <div class="tt"><small>TENTANDO ME TORNAR…</small><h1>{esc(m['titulo'])}</h1></div>
 <div class="intro">
  <p class="esse">Esse é <b>{esc(m['nome'])}</b>. Nasceu em {m['nascimento']}, em {esc(m['cidade'])}.</p>
  <div class="row"><span>PONTO FRACO</span><b>{esc(m['ponto_fraco'])}</b></div>
  <div class="row"><span>CONTADOR</span><b>{esc(m['contador'])}</b></div>
  <div class="row"><span>DIFICULDADE</span><b style="color:#f59e0b">{m['dificuldade']}</b></div>
  <div class="goal"><span>OBJETIVO</span>{esc(m['objetivo'])}</div>
 </div>
</section>"""


def fim(v):
    m = v.m
    res = m.get("resultado", "ok")
    lab = {"ok": ("ok", "✔ OBJETIVO CONCLUÍDO"), "no": ("no", "✘ NÃO CONCLUÍDO"), "parcial": ("", "◐ OBJETIVO PARCIAL")}[res]
    idoso = v.pessoa("eu_idoso")
    ano = int(m["nascimento"]) + int(m["morte"])
    return f"""
<div class="fim"><div class="hd"><div class="av">{bonecos.boneco(w=70, expr="feliz", **{k: val for k, val in idoso.items() if k != "expr"})}</div><div>
 <div class="k">FIM DA VIDA</div><div class="nm">{esc(m['nome'])}</div>
 <div class="dt">{m['nascimento']} – {ano} · {m['morte']} anos · {esc(m['causa'])}</div></div></div>
 <div class="grid"><div>Profissão final<b>{esc(m['profissao'])}</b></div><div>Patrimônio<b>{esc(m['patrimonio'])}</b></div>
 <div>Família<b>{esc(m.get('familia', '—'))}</b></div><div>{esc(m['contador'])}<b>{esc(m['contador_final'])}</b></div></div>
 {bars([int(x) for x in m['stats_fim'].split()])}
 <div class="res"><span class="{lab[0]}">{lab[1]}</span><span>🏅 {esc(m['titulo_final']).upper()}</span></div></div>"""


def render(v):
    nasc = int(v.m["nascimento"])
    out = [opener(v), '<div class="story">']
    licoes = []
    age, lines = None, []

    def flush():
        nonlocal age, lines
        if age is not None:
            out.append(f'<div class="age"><div class="n"><b>{age}</b><small>{nasc + int(age)}</small></div><div class="t">'
                       + "".join(f"<p>{esc(x)}</p>" for x in lines) + "</div></div>")
        age, lines = None, []

    for raw in v.body.strip().splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        mm = re.match(r"@(\d+)\s+(.*)", line)
        if mm:
            if mm[1] != age:
                flush(); age = mm[1]
            lines.append(mm[2]); continue
        flush()
        if line.startswith("& "):
            out.append(cena(v, line[2:]))
        elif line.startswith("# "):
            out.append(f'<div class="fase"><span>{esc(line[2:])}</span></div>')
        elif line.startswith("- "):
            who, _, said = line[2:].partition(":")
            out.append(f'<div class="dlg"><b>{esc(who.strip())}</b><p>{esc(said.strip())}</p></div>')
        elif line[:3] == "!! " or line[:2] in ("! ", "+ ", "% "):
            kind, rest = ("ruim", line[3:]) if line.startswith("!! ") else ({"!": "evento", "+": "conquista", "%": "fato"}[line[0]], line[2:])
            t, _, txt = rest.partition("|")
            icon = {"ruim": "⚠️", "evento": "📩", "conquista": "🏆", "fato": "📌"}[kind]
            out.append(f'<div class="ev {kind}"><div class="hd">{icon} {esc(t.strip()).upper()}</div><div class="bd"><p>{esc(txt.strip())}</p></div></div>')
        elif line.startswith("? "):
            parts = [p.strip() for p in line[2:].split("|")]
            opts = "".join(f'<div class="on">{esc(o[1:])}</div>' if o.startswith("*") else f"<div>{esc(o)}</div>" for o in parts[1:])
            out.append(f'<div class="ev escolha"><div class="hd">🤔 ESCOLHA</div><div class="bd"><p><b>{esc(parts[0])}</b></p><div class="opts">{opts}</div></div></div>')
        elif line.startswith("> "):
            out.append(f'<div class="nota"><span>💭</span><p>{esc(line[2:])}</p></div>')
        elif line.startswith("$ "):
            t, _, vals = line[2:].partition("|")
            out.append(f'<div class="snap"><div class="tt">📊 {esc(t.strip()).upper()}</div>{bars([int(x) for x in vals.split()])}</div>')
        elif line.startswith("~ "):
            out.append(f'<div class="skip">{esc(line[2:]).upper()}</div>')
        elif line.startswith("= "):
            licoes.append(line[2:])
        else:
            out.append(f'<p class="narr">{esc(line)}</p>')
    flush()
    out += [f'<div class="licao"><b>E VOCÊ?</b>{esc(l)}</div>' for l in licoes]
    out.append(fim(v))
    out.append("</div>")
    return "".join(out)


def load():
    items = []
    for fn in sorted(os.listdir(CONT)):
        p = os.path.join(CONT, fn)
        if fn.endswith(".txt"):
            items.append(("vida", Vida(open(p, encoding="utf-8").read())))
        elif fn.endswith(".html"):
            items.append(("html", open(p, encoding="utf-8").read()))
    return items


def toc(vidas, pages):
    rows = [("INÍCIO", "Como ler este livro", "inicio")] + [(f"VIDA #{v.m['numero']}", v.m["titulo"], "V" + v.m["numero"]) for v in vidas] + \
           [("JOGUE", "Sua vida em palitos", "jogue"), ("FIM", "Hall da Fama e avisos", "fim")]
    return '<table class="toc">' + "".join(
        f'<tr><td class="k">{k}</td><td><b>{esc(t)}</b></td><td class="pg">{pages.get(mid, "··")}</td></tr>' for k, t, mid in rows) + "</table>"


def hall(vidas):
    r = ['<table class="hall"><thead><tr><th></th><th>QUEM</th><th>VIROU</th><th>IDADE</th><th>OK?</th></tr></thead><tbody>']
    for v in vidas:
        r.append(f'<tr><td class="hv">{bonecos.boneco(w=40, **v.eu)}</td><td><b>{esc(v.m["nome"])}</b><br><small>{esc(v.m["titulo"])}</small></td>'
                 f'<td>{esc(v.m["titulo_final"])}</td><td class="mono">{v.m["morte"]}</td><td>{ {"ok": "✔", "no": "✘", "parcial": "◐"}[v.m.get("resultado", "ok")] }</td></tr>')
    return "".join(r) + "</tbody></table>"


def capa(vidas):
    nosize = ' width="100" height="150"'
    cells = "".join('<div class="c%d">%s</div>' % (i, bonecos.boneco(w=100, **dict(v.eu, bracos=v.m.get("pose_capa", "baixo"))).replace(nosize, ""))
                    for i, v in enumerate(vidas[:10]))
    return f"""
<section class="full cover">
 <svg class="bg" viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice">{cenas.fundo('palco', 4)}</svg>
 <div class="glow"></div>
 <div class="tag">◆ 10 VIDAS SIMULADAS ◆ DO NASCIMENTO AO FIM ◆</div>
 <div class="t1">TENTANDO TER</div><div class="t2">VIDAS</div><div class="t3">IMPOSSÍVEIS</div>
 <div class="sub">Tentando me tornar um matador, um super-herói, um general, um rei, a pessoa mais famosa do mundo…</div>
 <div class="lineup">{cells}</div>
 <div class="foot">HISTÓRIAS NO ESTILO SIMULADOR DE VIDA</div>
</section>"""


def assemble(pages):
    items = load()
    vidas = [x for k, x in items if k == "vida"]
    parts = [capa(vidas)]
    for k, x in items:
        if k == "vida":
            parts.append(render(x))
        else:
            s = x.replace("{{toc}}", toc(vidas, pages)).replace("{{hall}}", hall(vidas))
            s = re.sub(r"\{\{mark:([\w-]+)\}\}", lambda mm: marker(mm[1]), s)
            s = re.sub(r"\{\{bars:([\d ]+)\}\}", lambda mm: bars([int(i) for i in mm[1].split()]), s)
            s = re.sub(r"\{\{boneco:([^}]*)\}\}", lambda mm: bonecos.boneco(**{kk: (int(vv) if kk in ("w", "numero") else vv) for kk, vv in (p.split("=", 1) for p in shlex.split(mm[1]))}), s)
            s = re.sub(r"\{\{cena:([^}]*)\}\}", lambda mm: cena(vidas[0], mm[1]), s)
            parts.append(s)
    css = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{TITULO}</title><style>{css}</style></head><body>{"".join(parts)}</body></html>'


def to_pdf(doc, pdf):
    path = os.path.join(DIST, "ebook.html")
    open(path, "w", encoding="utf-8").write(doc)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{path}',{{waitUntil:'load'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{pdf}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)


def find_pages(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.check_output(["pdfinfo", pdf]).decode())[1])
    out = {}
    for i in range(1, n + 1):
        t = subprocess.check_output(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], stderr=subprocess.DEVNULL).decode("utf-8", "ignore")
        for mm in re.finditer(r"@@([\w-]+)@@", t):
            out.setdefault(mm[1], i)
    return out, n


def main():
    os.makedirs(DIST, exist_ok=True)
    pdf = os.path.join(DIST, PDF_NAME)
    to_pdf(assemble({}), pdf)
    pages, _ = find_pages(pdf)
    to_pdf(assemble(pages), pdf)
    p2, n = find_pages(pdf)
    if p2 != pages:
        to_pdf(assemble(p2), pdf); p2, n = find_pages(pdf)
    print(f"OK: {pdf} — {n} páginas\n  " + " ".join(f"{k}:{v}" for k, v in sorted(p2.items(), key=lambda kv: kv[1])))


if __name__ == "__main__":
    main()
