#!/usr/bin/env python3
"""Página de vendas de "Tentando Ter Vidas Impossíveis" (index.html único, imagens embutidas).

Uso: python3 ebook-palito/pagina-de-vendas/gerar.py [LINK_DO_CHECKOUT]
"""
import base64
import io
import os
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.dirname(HERE)
sys.path.insert(0, BOOK)
import bonecos  # noqa: E402
import build  # noqa: E402
import cenas  # noqa: E402

CHECKOUT = sys.argv[1] if len(sys.argv) > 1 else "https://pay.hotmart.com/SEU-LINK-AQUI"
PDF = os.path.join(BOOK, "dist", "Tentando-Ter-Vidas-Impossiveis.pdf")
NOSIZE = ' width="100" height="150"'


def page_img(n, width=520):
    out = os.path.join(HERE, f"_p{n}")
    subprocess.run(["pdftoppm", "-r", "200", "-png", "-f", str(n), "-l", str(n), "-singlefile", PDF, out], check=True, stderr=subprocess.DEVNULL)
    img = Image.open(out + ".png").convert("RGB")
    os.remove(out + ".png")
    img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=80, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def bn(spec, **over):
    kw = dict(spec, **over)
    return bonecos.boneco(w=100, **kw).replace(NOSIZE, "")


def cena(tipo, seed, pessoas, hud=(), card=None, cls=""):
    """pessoas: lista de (spec, x%, escala, fala)"""
    h = [f'<figure class="cena {cls}"><svg class="bg" viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice">{cenas.fundo(tipo, seed)}</svg>']
    for spec, x, s, fala in pessoas:
        w = 31 * s
        h.append(f'<div class="p" style="left:{x - w / 2:.1f}%;width:{w:.1f}%">{bn(spec)}' + (f'<div class="fala">{fala}</div>' if fala else "") + "</div>")
    if hud:
        h.append('<div class="hud">' + "".join(f"<span>{x}</span>" for x in hud) + "</div>")
    if card:
        h.append(f'<div class="card"><b>{card[0]}</b>{card[1]}</div>')
    return "".join(h) + "</figure>"


def main():
    vidas = []
    for fn in sorted(os.listdir(os.path.join(BOOK, "conteudo"))):
        if fn.endswith(".txt"):
            vidas.append(build.Vida(open(os.path.join(BOOK, "conteudo", fn), encoding="utf-8").read()))
    V = {v.m["numero"]: v for v in vidas}
    rui = V["01"]

    hooks = {
        "01": "Virou o matador mais temido do mundo… sem nunca ter matado ninguém.",
        "02": "Ganhou superpoderes com um raio. Contou para o bairro inteiro no mesmo dia.",
        "03": "Comandou milhares de soldados. Antes, não acordava nem com três despertadores.",
        "04": "A melhor do mundo com a direita. A final da Copa caiu na esquerda.",
        "05": "Passa dos 300 km/h sem piscar. Vomita numa carona de táxi.",
        "06": "Os fãs dobravam todo ano até chegar a 8 bilhões. E a vergonha de cantar?",
        "07": "Era o 34º na fila do trono. Aí os 33 da frente desistiram.",
        "08": "Esquecia a mochila. Criou o app que lembra o mundo inteiro.",
        "09": "Resolveu o maior caso do país porque se perdeu. Duas vezes.",
        "10": "Vivia atrasado. Virou o homem mais rápido do planeta.",
    }
    cards = "".join(
        f'<div class="vida" style="--c:{v.m["cor1"]}"><div class="av">{bn(v.eu, bracos=v.m.get("pose_capa", "baixo"))}</div>'
        f'<div class="vt"><span class="n">VIDA #{v.m["numero"]}</span><h3>{v.m["titulo"]}</h3><p>{hooks[v.m["numero"]]}</p>'
        f'<span class="pf">⚠ Ponto fraco: {v.m["ponto_fraco"]}</span></div></div>' for v in vidas)

    lineup = "".join(f'<div class="l{i}">{bn(v.eu, bracos=v.m.get("pose_capa", "baixo"))}</div>' for i, v in enumerate(vidas))

    hero_scene = cena("cidade_noite", 7, [(rui.eu, 50, 1.25, None)], ("IDADE 29", "🎯 12 CONTRATOS", "☠️ 0 VÍTIMAS"), ("O SILÊNCIO", "o matador mais temido do mundo"), "hero-sc")
    sc1 = cena("hospital", 3, [(rui.pessoa("eu_crianca") | {"expr": "surpreso"}, 36, 1, "Isso é… sangue?"), (rui.elenco["mae"], 72, 1, None)], ("IDADE 6", "🎯 0 CONTRATOS"), ("VACINA", "uma gotinha de sangue"))
    sc2 = cena("cidade_noite", 3, [(rui.pessoa("eu_jovem") | {"expr": "surpreso"}, 32, 1, None), (rui.elenco["chefe"], 68, 1, None)], ("IDADE 24", "🎯 0 CONTRATOS"), ("DOM LAURO", "chefe da máfia da cidade"))
    sc3 = cena("tribunal", 2, [(rui.elenco["padeiro"] | {"expr": "feliz", "bracos": "acena"}, 22, .8, None), (rui.eu | {"expr": "feliz"}, 50, .9, None), (rui.elenco["chefe"] | {"expr": "bravo"}, 80, .9, None)], ("IDADE 35", "☠️ 0 VÍTIMAS"))

    prev = "".join(f'<figure><img src="{page_img(n)}" alt="{t}"><figcaption>{t}</figcaption></figure>' for n, t in [
        (5, "A abertura de cada vida"), (10, "Cenas com contador na tela"), (18, "Falas e cartões"), (22, "O cartão de fim da vida")])

    faq = [
        ("Como recebo o e-book?", "Depois que o pagamento é aprovado, a Hotmart envia o acesso para o seu e-mail. O livro é um PDF que você pode baixar e guardar."),
        ("Dá para ler no celular?", "Sim. O livro foi diagramado em formato de bolso, pensado para ler no celular."),
        ("Preciso jogar algum jogo para entender?", "Não. As histórias são completas e divertidas para qualquer pessoa. Se você joga simuladores de vida, vai reconhecer o estilo e ainda ganha desafios para testar."),
        ("Tem violência pesada na história do matador?", "Não. É a vida de um matador de aluguel que nunca matou ninguém: ele forja as mortes com maquiagem de cinema. Não tem cenas violentas."),
        ("As histórias são reais?", "Não. São histórias de ficção no estilo dos simuladores de vida. Os fatos marcados com 📌 são reais e servem para comparação."),
        ("É um produto oficial do BitLife?", "Não. É uma obra independente, inspirada no gênero dos simuladores de vida, sem ligação com a desenvolvedora do jogo."),
    ]
    faq_h = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    cta = lambda t, c="": f'<a class="cta {c}" href="{CHECKOUT}">{t}<span>→</span></a>'

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tentando Ter Vidas Impossíveis</title>
<meta name="description" content="10 vidas simuladas do nascimento ao fim: um matador, um super-herói, um general, um rei, a pessoa mais famosa do mundo. 133 páginas ilustradas.">
<meta property="og:title" content="Tentando Ter Vidas Impossíveis"><meta name="theme-color" content="#22223a">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#fbf7f0;--ink:#22223a;--dim:#6f6a86;--line:#ebe3d4;--acc:#ff5a36;--acc2:#2f6fed;--y:#fcd34d}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}html,body{{overflow-x:clip}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
img{{max-width:100%;display:block}} svg{{display:block}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
.k{{font:800 13px "JetBrains Mono",monospace;letter-spacing:.18em;color:var(--acc);text-transform:uppercase}}
h1,h2,h3{{margin:0;line-height:1.05;font-weight:900;letter-spacing:-.01em}}
h2{{font-size:clamp(30px,4.6vw,46px);margin:10px 0 14px}} h2 em{{font-style:normal;color:var(--acc)}}
section{{padding:76px 0}} .center{{text-align:center}} .lead{{font-size:19px;max-width:720px}} .center .lead{{margin:0 auto}}

/* cena estilo do livro */
.cena{{position:relative;margin:0;aspect-ratio:400/240;border-radius:18px;overflow:hidden;box-shadow:0 6px 0 #e2d7c3}}
.cena .bg{{position:absolute;inset:0;width:100%;height:100%}}
.cena .p{{position:absolute;bottom:3%}} .cena .p svg{{width:100%;height:auto;filter:drop-shadow(0 3px 0 rgba(0,0,0,.12))}}
.cena .fala{{position:absolute;bottom:92%;left:50%;transform:translateX(-50%);background:#fff;border:2.5px solid var(--ink);border-radius:12px;padding:5px 11px;font:800 clamp(10px,1.4vw,14px)/1.2 Inter;white-space:nowrap;box-shadow:3px 3px 0 rgba(34,34,58,.25)}}
.cena .fala:after{{content:"";position:absolute;left:50%;bottom:-8px;width:11px;height:11px;background:#fff;border-right:2.5px solid var(--ink);border-bottom:2.5px solid var(--ink);transform:translateX(-50%) rotate(45deg)}}
.cena .hud{{position:absolute;top:5%;left:3.5%;display:flex;flex-direction:column;gap:5px;align-items:flex-start}}
.cena .hud span{{background:rgba(20,20,36,.84);color:#fff;font:800 clamp(9px,1.2vw,13px) "JetBrains Mono";padding:4px 9px;border-radius:7px;border:1px solid rgba(255,255,255,.35)}}
.cena .hud span:first-child{{font-size:clamp(8px,1vw,11px);letter-spacing:.14em;color:#d1d5db}}
.cena .card{{position:absolute;right:3.5%;top:5%;background:rgba(20,20,36,.88);color:#e5e7eb;border-radius:7px;padding:6px 11px;font:600 clamp(9px,1.1vw,12px)/1.25 Inter;max-width:44%;border-left:5px solid var(--acc)}}
.cena .card b{{display:block;font:900 clamp(11px,1.4vw,15px) Inter;color:#fff}}

/* hero */
.hero{{background:#0b1026;color:#fff;position:relative;overflow:hidden;padding:40px 0 70px}}
.hero:before{{content:"";position:absolute;inset:0;background:radial-gradient(circle at 70% 35%,rgba(255,90,54,.35),transparent 50%),radial-gradient(circle at 10% 90%,rgba(47,111,237,.3),transparent 45%)}}
.hero .grid{{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:34px;align-items:center}}
.pill{{display:inline-block;background:var(--y);color:var(--ink);border-radius:999px;padding:7px 16px;font:800 12px "JetBrains Mono";letter-spacing:.14em}}
.pre{{font:800 15px "JetBrains Mono";letter-spacing:.24em;color:#fde68a;margin:22px 0 6px}}
.hero h1{{font-size:clamp(44px,7vw,84px);line-height:.95}}
.hero h1 .v{{display:block;color:var(--y);font-size:1.15em;text-shadow:0 7px 0 #be123c}}
.hero h1 .i{{display:block;font-size:.72em;text-shadow:0 5px 0 #be123c}}
.hero .sub{{font-size:19px;font-weight:600;margin:22px 0;max-width:540px;color:#e5e7eb}}
.checks{{list-style:none;padding:0;margin:0 0 30px;display:grid;gap:10px}}
.checks li{{display:flex;gap:10px;font-weight:700}}
.checks li:before{{content:"✓";flex:none;width:26px;height:26px;border-radius:8px;background:var(--y);color:var(--ink);font:900 15px/26px Inter;text-align:center}}
.hero-sc{{box-shadow:0 0 0 4px #fff,0 18px 0 #be123c,0 40px 70px rgba(0,0,0,.5);transform:rotate(2deg)}}
.lineup{{position:relative;display:grid;grid-template-columns:repeat(10,1fr);gap:4px;margin-top:46px}}
.lineup div svg{{width:100%;height:auto;filter:drop-shadow(0 4px 0 rgba(0,0,0,.35))}}
.lineup div:nth-child(odd){{transform:translateY(10px)}}

.cta{{display:inline-flex;align-items:center;justify-content:center;gap:12px;text-decoration:none;color:var(--ink);background:var(--y);font:900 20px Inter;text-transform:uppercase;padding:19px 34px;border-radius:999px;border:4px solid var(--ink);box-shadow:0 8px 0 var(--ink);transition:transform .12s,box-shadow .12s}}
.cta span{{font-size:24px;transition:transform .12s}} .cta:hover{{transform:translateY(-3px);box-shadow:0 11px 0 var(--ink)}} .cta:hover span{{transform:translateX(4px)}}
.cta:active{{transform:translateY(5px);box-shadow:0 3px 0 var(--ink)}} .hero .cta{{border-color:#fff;box-shadow:0 8px 0 #be123c}}
.cta.big{{font-size:22px;padding:22px 40px}}
.safe{{display:flex;flex-wrap:wrap;gap:16px;margin-top:18px;font-size:14px;font-weight:700;opacity:.9}} .center .safe{{justify-content:center}}

.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:-40px;position:relative;z-index:2}}
.stat{{background:var(--ink);color:#fff;border-radius:18px;padding:20px 10px;text-align:center;box-shadow:0 6px 0 var(--acc)}}
.stat .n{{font:900 46px/1 Inter;color:var(--y)}} .stat .t{{font:800 12px "JetBrains Mono";letter-spacing:.1em;margin-top:8px;color:#d1d5db}}

/* amostra */
.amostra{{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center}}
.log{{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:0 6px 0 #e2d7c3}}
.narr{{font-weight:600;font-size:17px;border-left:5px solid #f3d9a4;padding-left:14px;margin:0 0 16px}}
.age{{display:grid;grid-template-columns:56px 1fr;gap:12px;margin-bottom:12px}}
.age .n{{text-align:center;background:var(--bg);border:2px solid var(--line);border-radius:10px;padding:6px 0;height:fit-content}}
.age .n b{{display:block;font:900 22px/1 Inter;color:var(--acc2)}} .age .n small{{font:800 10px "JetBrains Mono";color:var(--dim)}}
.age p{{margin:4px 0 0;font-size:15.5px}}
.esc{{border:1px solid var(--line);border-radius:12px;overflow:hidden;margin-top:14px}}
.esc .hd{{background:#0ea5e9;color:#fff;font:800 12px "JetBrains Mono";letter-spacing:.14em;padding:6px 12px}}
.esc .bd{{padding:12px}} .esc .bd b{{display:block;margin-bottom:8px}}
.esc .o{{border:2px solid #ded6c6;border-radius:10px;padding:7px 12px;margin-top:6px;font-weight:700;font-size:15px;color:#9a94ad}}
.esc .o.on{{border-color:#0ea5e9;background:#e0f2fe;color:#075985}} .esc .o.on:after{{content:"  ✔ ESCOLHIDO";font:800 10px "JetBrains Mono";color:#0284c7}}

.vidas{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:32px 0 40px}}
.vida{{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:14px 18px 14px 10px;box-shadow:0 6px 0 #e2d7c3;border-left:6px solid var(--c);transition:transform .15s}}
.vida:hover{{transform:translateY(-3px)}}
.vida .av{{flex:none;width:86px}} .vida .av svg{{width:100%;height:auto}}
.vida .n{{font:800 11px "JetBrains Mono";letter-spacing:.14em;color:var(--c)}}
.vida h3{{font-size:19px;margin:3px 0 5px}} .vida p{{margin:0 0 6px;font-size:15px;line-height:1.45;color:#4a4670}}
.vida .pf{{display:inline-block;font:800 11.5px "JetBrains Mono";color:var(--ink);background:#fff3d6;border-radius:6px;padding:3px 8px}}

.feat{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:30px 0 36px}}
.feat div{{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 6px 0 #e2d7c3}}
.feat b{{display:block;font-size:18px;margin:8px 0 4px}} .feat p{{margin:0;color:#4a4670;font-size:15.5px}} .feat .e{{font-size:32px}}
.cenas3{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:26px}}
.prev{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px}}
.prev figure{{margin:0}} .prev img{{border-radius:12px;border:4px solid #fff;box-shadow:0 8px 0 #e2d7c3,0 20px 40px rgba(34,34,58,.15)}}
.prev figcaption{{text-align:center;font-weight:800;font-size:14px;margin-top:12px;color:#4a4670}}

.offer{{max-width:640px;margin:0 auto;background:var(--ink);color:#fff;border-radius:28px;padding:34px 30px;text-align:center;box-shadow:0 12px 0 var(--acc)}}
.offer .row{{display:flex;justify-content:center;gap:4px;margin-bottom:12px}} .offer .row div{{width:56px}} .offer .row svg{{width:100%;height:auto}}
.offer ul{{text-align:left;list-style:none;padding:0;margin:20px 0 28px;display:grid;gap:9px}}
.offer li{{display:flex;gap:10px;font-weight:700}} .offer li:before{{content:"◆";color:var(--y)}}
.offer .cta{{border-color:#fff;box-shadow:0 8px 0 var(--acc)}}
.faq{{max-width:760px;margin:28px auto 0;display:grid;gap:12px}}
details{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 22px;box-shadow:0 4px 0 #e2d7c3}}
summary{{cursor:pointer;font-weight:800;font-size:18px;list-style:none;display:flex;justify-content:space-between;gap:12px}}
summary::-webkit-details-marker{{display:none}} summary:after{{content:"+";color:var(--acc);font-size:26px;line-height:1}} details[open] summary:after{{content:"–"}}
details p{{margin:12px 0 0;color:#4a4670}}
footer{{padding:34px 0 120px;text-align:center;font-size:13px;color:#8a86a8}} footer p{{max-width:760px;margin:0 auto 8px}}
.sticky{{position:fixed;left:0;right:0;bottom:0;z-index:50;padding:12px 16px calc(14px + env(safe-area-inset-bottom));background:rgba(251,247,240,.95);backdrop-filter:blur(8px);border-top:1px solid var(--line);display:none;transform:translateY(120%);transition:transform .25s}}
.sticky.on{{transform:none}} .sticky .cta{{width:100%;font-size:17px;padding:15px 20px}}
@media (max-width:860px){{
 .hero .grid,.amostra,.vidas,.feat,.cenas3{{grid-template-columns:1fr}}
 .stats,.prev{{grid-template-columns:1fr 1fr}}
 .lineup{{grid-template-columns:repeat(5,1fr)}}
 section{{padding:58px 0}} .cta{{width:100%}} .sticky{{display:block}}
 .hero-sc{{transform:none}}
}}
</style></head><body>

<header class="hero"><div class="wrap">
 <div class="grid">
  <div>
   <span class="pill">◆ NOVO E-BOOK · 133 PÁGINAS ILUSTRADAS</span>
   <div class="pre">TENTANDO ME TORNAR…</div>
   <h1>TENTANDO TER <span class="v">VIDAS</span><span class="i">IMPOSSÍVEIS</span></h1>
   <p class="sub">10 vidas inteiras no estilo simulador de vida, do primeiro choro ao último dia. Um matador, um super-herói, um general, um rei, a pessoa mais famosa do mundo… e cada um com um ponto fraco que volta na pior hora.</p>
   <ul class="checks"><li>10 vidas completas, contadas ano a ano</li><li>85 cenas ilustradas com personagens palito</li><li>Escolhas, reviravoltas, vilões e finais surpreendentes</li></ul>
   {cta("Quero viver essas vidas", "big")}
   <div class="safe"><span>🔒 Compra segura pela Hotmart</span><span>⚡ Acesso por e-mail após a aprovação</span></div>
  </div>
  <div>{hero_scene}</div>
 </div>
 <div class="lineup">{lineup}</div>
</div></header>

<div class="wrap"><div class="stats">
 <div class="stat"><div class="n">10</div><div class="t">VIDAS</div></div>
 <div class="stat"><div class="n">133</div><div class="t">PÁGINAS</div></div>
 <div class="stat"><div class="n">85</div><div class="t">CENAS ILUSTRADAS</div></div>
 <div class="stat"><div class="n">32</div><div class="t">ESCOLHAS</div></div>
</div></div>

<section><div class="wrap">
 <div class="center"><div class="k">◆ Uma amostra</div><h2>Esse é o Rui. <em>Ele desmaia com sangue.</em></h2>
 <p class="lead">Daqui a 30 anos, ele vai ser o matador de aluguel mais temido do planeta. Faz a conta.</p></div>
 <div class="amostra" style="margin-top:34px">
  {sc1}
  <div class="log">
   <p class="narr">Detalhe importante: o Rui desmaia quando vê sangue. Qualquer quantidade. Até em desenho animado. Guarda essa informação.</p>
   <div class="age"><div class="n"><b>11</b><small>2005</small></div><p>Pintei manchas vermelhas no rosto com a maquiagem da minha mãe e disse que era catapora. Minha mãe, a enfermeira, foi a única que não acreditou.</p></div>
   <div class="age"><div class="n"><b>24</b><small>2018</small></div><p>Num bar da cidade, um homem de terno roxo sentou na minha mesa. Ele já sabia o meu nome.</p></div>
   <div class="esc"><div class="hd">🤔 ESCOLHA</div><div class="bd"><b>O que fazer com a proposta?</b>
    <div class="o">Recusar e chamar a polícia</div><div class="o">Aceitar de verdade</div><div class="o on">Aceitar… com um plano secreto</div></div></div>
  </div>
 </div>
 <div class="cenas3">{sc2}{sc3}{cena("telhado", 4, [(rui.eu, 50, 1.15, None)], ("IDADE 29", "🎯 12 CONTRATOS", "☠️ 0 VÍTIMAS"), ("INTERPOL", "lista dos mais procurados"))}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="center"><div class="k">◆ Escolha sua vida</div><h2>10 vidas. <em>10 pontos fracos.</em></h2>
 <p class="lead">Cada personagem tem um objetivo impossível e um defeito que parece acabar com tudo. Parece.</p></div>
 <div class="vidas">{cards}</div>
 <div class="center">{cta("Quero ler todas as vidas")}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="center"><div class="k">◆ Igual a um simulador</div><h2>Feito para ler <em>como se estivesse jogando</em></h2></div>
 <div class="feat">
  <div><span class="e">📅</span><b>Ano a ano</b><p>A vida inteira em registros por idade, igual ao simulador.</p></div>
  <div><span class="e">🎬</span><b>Cenas com contador</b><p>Ilustrações com a idade, o objetivo e o contador da vida na tela.</p></div>
  <div><span class="e">🤔</span><b>32 escolhas</b><p>Pense no que você faria antes de ver o que o personagem escolheu.</p></div>
  <div><span class="e">💬</span><b>Diálogos</b><p>Mães, rivais, vilões e melhores amigos com falas que fazem rir.</p></div>
  <div><span class="e">📌</span><b>Fatos reais</b><p>14 curiosidades verdadeiras para comparar com a vida simulada.</p></div>
  <div><span class="e">🪦</span><b>Fim de vida</b><p>Cartão final com profissão, patrimônio, família e se o objetivo foi cumprido.</p></div>
 </div>
 <div class="prev">{prev}</div>
</div></section>

<section id="oferta" style="padding-top:20px"><div class="wrap">
 <div class="offer">
  <div class="row">{"".join(f"<div>{bn(v.eu, bracos=v.m.get('pose_capa', 'baixo'))}</div>" for v in vidas[:6])}</div>
  <div class="k" style="color:var(--y)">◆ Acesso completo</div>
  <h2 style="font-size:34px">Tentando Ter Vidas Impossíveis</h2>
  <ul>
   <li>E-book completo em PDF com 133 páginas</li>
   <li>10 vidas do nascimento ao fim, com reviravoltas e vilões</li>
   <li>85 cenas ilustradas com personagens palito</li>
   <li>Ficha "Sua vida em palitos" + 12 vidas-desafio</li>
   <li>Feito para ler no celular</li>
  </ul>
  {cta("Quero meu acesso agora", "big")}
  <div class="safe" style="justify-content:center"><span>🔒 Pagamento seguro Hotmart</span><span>📩 Acesso enviado por e-mail</span></div>
 </div>
</div></section>

<section style="padding-top:20px"><div class="wrap">
 <div class="center"><div class="k">◆ Dúvidas</div><h2>Perguntas <em>frequentes</em></h2></div>
 <div class="faq">{faq_h}</div>
 <div class="center" style="margin-top:42px">{cta("Começar minha primeira vida")}</div>
</div></section>

<footer><div class="wrap">
 <p>© 2026 Tentando Ter Vidas Impossíveis. Produto digital independente, vendido e entregue pela Hotmart.</p>
 <p>Obra de ficção inspirada no gênero dos simuladores de vida. Não é afiliada, patrocinada nem aprovada pela Candywriter LLC, desenvolvedora do BitLife, nem por outra empresa. BitLife é marca de seus respectivos donos.</p>
</div></footer>
<div class="sticky" id="sticky">{cta("Quero meu livro")}</div>
<script>(function(){{var s=document.getElementById('sticky'),h=document.querySelector('.hero');function u(){{try{{s.classList.toggle('on',window.scrollY>h.offsetHeight*0.8)}}catch(e){{}}}}window.addEventListener('scroll',u,{{passive:true}});u();}})();</script>
</body></html>"""
    out = os.path.join(HERE, "index.html")
    open(out, "w", encoding="utf-8").write(html)
    print("OK", out, f"{len(html) / 1024:.0f} KB", html.count(CHECKOUT), "links")


if __name__ == "__main__":
    main()
