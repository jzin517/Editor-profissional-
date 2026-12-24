#!/usr/bin/env python3
"""Gera o e-book "Grana no Grau" (guia NÃO OFICIAL do Projeto Grau 2).

Uso: python3 ebook-grau/build.py  ->  ebook-grau/dist/Grana-no-Grau.pdf

Conteúdo em conteudo/*.html. Atalhos:
  {{moto:tipo:cor:largura[:grau]}}   ilustração de moto (naked, trail, esportiva, bigtrail, pop)
  {{ic:nome:tamanho}}                ícone redondo (ver arte.GLYPH)
  {{mapa}}                           mapa ilustrativo
  {{parte:N:Título:subtítulo:tipo:cor}} página de abertura de parte
  {{mark:id}}  {{toc}}
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import arte  # noqa: E402

DIST = os.path.join(HERE, "dist")
CONT = os.path.join(HERE, "conteudo")
PDF = os.path.join(DIST, "Grana-no-Grau.pdf")

PARTES = []


def marker(mid):
    return f'<span style="font-size:2px;color:#111318;position:absolute">@@{mid}@@</span>'


def parte(n, titulo, sub, tipo, cor):
    PARTES.append((n, titulo, sub))
    return f"""
<section class="full opener" style="background-image:url('IMG/parte{int(n)}.jpg')">{marker('P' + n)}
 <div class="speed"></div>
 <div class="stripe"></div>
 <div class="pn">PARTE<b>{n}</b></div>
 <div class="om">{arte.moto(tipo, cor, 500, grau=14)}</div>
 <div class="bign">{n}</div>
 <h1>{titulo}</h1>
 <p class="os">{sub}</p>
 <div class="foot"><span>GRANA NO GRAU</span><span>GUIA NÃO OFICIAL</span></div>
</section>"""


def capa():
    return f"""
<section class="full cover" style="background-image:url('IMG/capa.jpg')">
 <div class="glow"></div>
 <div class="tag">GUIA NÃO OFICIAL · PROJETO GRAU 2</div>
 <div class="t1">GRANA</div>
 <div class="t2">NO GRAU</div>
 <div class="sub">Dinheiro, mapa, missões, motos, polícia, segredos e teorias: tudo pra você parar de rodar perdido.</div>
 <div class="cm">{arte.moto('esportiva', '#ff7a00', 470, grau=12)}</div>
 <div class="badges"><span>💰 RANKING DA GRANA</span><span>🗺️ MAPA EXPLICADO</span><span>🏍️ MOTOS</span></div>
 <div class="ft">Guia feito por fã. Não é oficial e não tem ligação com os criadores do jogo.</div>
</section>"""


def toc(pages):
    rows = [("INÍCIO", "Antes de acelerar", "", "inicio")] + [(f"PARTE {n}", t, s, "P" + n) for n, t, s in PARTES] + [("FIM", "Aviso legal", "", "fim")]
    return '<div class="toc">' + "".join(
        f'<div class="row"><span class="k">{k}</span><span class="ti">{t}</span><span class="pg">{pages.get(mid, "··")}</span></div>' for k, t, s, mid in rows) + "</div>"


def expand(s, pages):
    s = re.sub(r"\{\{parte:([^:}]+):([^:}]+):([^:}]+):(\w+):(#[0-9a-fA-F]+)\}\}", lambda m: parte(*m.groups()), s)
    s = re.sub(r"\{\{moto:(\w+):(#[0-9a-fA-F]+):(\d+)(?::(\d+))?\}\}", lambda m: arte.moto(m[1], m[2], int(m[3]), grau=int(m[4] or 0)), s)
    s = re.sub(r"\{\{ic:(\w+):(\d+)\}\}", lambda m: arte.ic(m[1], int(m[2])), s)
    s = s.replace("{{mapa}}", arte.mapa(520))
    s = re.sub(r"\{\{hero:(\d+):(\w+):(#[0-9a-fA-F]+):([^}]+)\}\}", lambda m: f'<div class="hero-img" style="background-image:url(\'IMG/parte{m[1]}.jpg\')">{arte.moto(m[2], m[3], 300, grau=10)}<span class="cap">{m[4]}</span></div>', s)
    s = re.sub(r"\{\{mark:([\w-]+)\}\}", lambda m: marker(m[1]), s)
    return s


def assemble(pages):
    PARTES.clear()
    body = [capa()]
    chunks = [open(os.path.join(CONT, f), encoding="utf-8").read() for f in sorted(os.listdir(CONT)) if f.endswith(".html")]
    expanded = [expand(c, pages) for c in chunks]
    body += [e.replace("{{toc}}", toc(pages)) for e in expanded]
    body = [b.replace("IMG/", "file://" + os.path.join(HERE, "img") + "/") for b in body]
    css = open(os.path.join(HERE, "style.css"), encoding="utf-8").read().replace("FONTS/", "file://" + os.path.join(HERE, "fonts") + "/").replace("IMG/", "file://" + os.path.join(HERE, "img") + "/")
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Grana no Grau</title><style>{css}</style></head><body>{"".join(body)}</body></html>'


def render(doc):
    path = os.path.join(DIST, "ebook.html")
    open(path, "w", encoding="utf-8").write(doc)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{path}',{{waitUntil:'load'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{PDF}',preferCSSPageSize:true,printBackground:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)


def pages_of():
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.check_output(["pdfinfo", PDF]).decode())[1])
    out = {}
    for i in range(1, n + 1):
        t = subprocess.check_output(["pdftotext", "-f", str(i), "-l", str(i), PDF, "-"], stderr=subprocess.DEVNULL).decode("utf-8", "ignore")
        for m in re.finditer(r"@@([\w-]+)@@", t):
            out.setdefault(m[1], i)
    return out, n


def main():
    os.makedirs(DIST, exist_ok=True)
    if not os.path.exists(os.path.join(HERE, "img", "capa.jpg")):
        import texturas
        texturas.main()
    render(assemble({}))
    p, _ = pages_of()
    render(assemble(p))
    p2, n = pages_of()
    if p2 != p:
        render(assemble(p2)); p2, n = pages_of()
    print(f"OK: {PDF} — {n} páginas\n  " + " ".join(f"{k}:{v}" for k, v in sorted(p2.items(), key=lambda kv: kv[1])))


if __name__ == "__main__":
    main()
