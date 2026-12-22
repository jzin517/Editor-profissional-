#!/usr/bin/env python3
"""Página de vendas do curso GrowTube Pro (index.html único, imagem embutida).

Uso: python3 curso-youtube/gerar.py [LINK_DO_CHECKOUT]
"""
import base64
import io
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHECKOUT = sys.argv[1] if len(sys.argv) > 1 else "https://pay.hotmart.com/SEU-LINK-AQUI"


def uri(path, width):
    img = Image.open(path)
    img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=88, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


# Números reais do canal (print do YouTube Studio enviado pelo dono do canal)
VIDEOS = [
    ("Tentando me tornar o mentalista", "1,1 mi"),
    ("Tentando me tornar a pessoa mais rica do mundo", "351 mil"),
    ("Tentando me tornar o maior lutador do mundo", "331 mil"),
    ("Tentando virar o presidente do Brasil", "298 mil"),
    ("Tentando me tornar o maior jogador do mundo", "233 mil"),
    ("Tentando sobreviver a um apocalipse zumbi", "218 mil"),
]

MODULOS = [
    ("01", "Nicho e formato", "Como escolher um tema que você aguenta gravar por anos e criar uma série que o público reconhece de longe, como o meu \"Tentando me tornar…\"."),
    ("02", "Ideias e títulos", "De onde tirar ideias que as pessoas já querem assistir e como escrever títulos com objetivo claro."),
    ("03", "Miniaturas que dão clique", "Rosto, texto curto e contraste: o que faz alguém parar de rolar a tela."),
    ("04", "Roteiro: objetivo e contexto", "Todo vídeo precisa de duas coisas. Sem elas, a pessoa sai nos primeiros segundos."),
    ("05", "Ritmo e edição", "Cortar o que não precisa, acabar com as pausas e colocar elementos na tela para a história avançar."),
    ("06", "Retenção e estatísticas", "Ler o YouTube Studio para entender onde as pessoas saem e o que fazer no próximo vídeo."),
    ("07", "Shorts para crescer", "Usar vídeos curtos para trazer gente nova para o canal."),
    ("08", "Ganhar dinheiro com o canal", "Monetização, produtos digitais e como transformar visualização em renda."),
]

DORES = [
    "Seus vídeos não passam de 100 visualizações",
    "Você posta, posta, posta e o canal não sai do lugar",
    "Você acha que precisa de câmera boa e PC gamer para crescer",
    "As pessoas clicam, mas saem nos primeiros segundos",
    "Você não sabe o que gravar no próximo vídeo",
    "Você vê canais menores que o seu explodindo e não entende por quê",
]

FAQ = [
    ("Preciso de equipamento caro?", "Não. Câmera boa, PC gamer e muitos seguidores não são o que faz um vídeo dar certo. O que faz é roteiro, ritmo e edição, e isso dá para fazer com o celular."),
    ("Funciona para qualquer nicho?", "Os princípios de título, miniatura, roteiro, ritmo e retenção valem para qualquer canal. Os exemplos do curso vêm do meu canal de games, onde eu testei tudo na prática."),
    ("Em quanto tempo eu vou crescer?", "Depende do seu nicho, da sua constância e da sua dedicação. Ninguém sério pode prometer números. O que o curso entrega é o método que eu uso, para você parar de errar no escuro."),
    ("Como recebo o acesso?", "Depois que o pagamento é aprovado, a Hotmart envia o acesso para o seu e-mail."),
    ("E se eu não gostar?", "Você tem 7 dias de garantia. Se não gostar, pede o reembolso direto pela Hotmart."),
]


def main():
    pers = uri(os.path.join(ROOT, "ebook", "divulgacao", "personagem.png"), 520)
    cta = lambda t, c="": f'<a class="cta {c}" href="{CHECKOUT}">{t}<span>→</span></a>'
    vids = "".join(f'<div class="vd"><div class="th"><span>▶</span></div><div class="vi"><b>{t}</b><small>{v} visualizações</small></div><div class="vn">{v}</div></div>' for t, v in VIDEOS)
    mods = "".join(f'<div class="md"><span class="mn">{n}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for n, t, d in MODULOS)
    dores = "".join(f"<li>{d}</li>" for d in DORES)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GrowTube Pro · Aprenda a crescer no YouTube</title>
<meta name="description" content="O método que eu usei para levar meu canal a cerca de 30 mil inscritos e milhões de visualizações: título, miniatura, roteiro, ritmo e edição.">
<meta name="theme-color" content="#0b0b12">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@800&display=swap" rel="stylesheet">
<style>
:root{{--bg:#0b0b12;--p:#14141f;--p2:#1b1b2a;--line:#2a2a3d;--t:#d7d7e6;--dim:#9393ad;--r:#ff2e4d;--r2:#ff7a45;--y:#ffd23f;--g:#22c55e}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}html,body{{overflow-x:clip}}
body{{margin:0;background:var(--bg);color:var(--t);font:400 17px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
img{{max-width:100%;display:block}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
.k{{font:800 13px "JetBrains Mono",monospace;letter-spacing:.18em;color:var(--r);text-transform:uppercase}}
h1,h2,h3{{margin:0;color:#fff;line-height:1.05;font-weight:900;letter-spacing:-.015em}}
h2{{font-size:clamp(30px,4.6vw,46px);margin:10px 0 14px}} h2 em{{font-style:normal;background:linear-gradient(90deg,var(--r),var(--r2));-webkit-background-clip:text;color:transparent}}
section{{padding:80px 0}} .center{{text-align:center}} .lead{{font-size:19px;max-width:720px}} .center .lead{{margin:0 auto}}

.hero{{position:relative;overflow:hidden;padding:46px 0 80px;background:radial-gradient(circle at 78% 30%,rgba(255,46,77,.28),transparent 45%),radial-gradient(circle at 5% 100%,rgba(255,122,69,.18),transparent 45%)}}
.hero .grid{{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center}}
.pill{{display:inline-flex;align-items:center;gap:8px;border:1px solid #3a3a55;background:#14141f;border-radius:999px;padding:7px 14px;font:800 12px "JetBrains Mono";letter-spacing:.12em;color:#fff}}
.pill i{{width:8px;height:8px;border-radius:50%;background:var(--r);box-shadow:0 0 0 4px rgba(255,46,77,.25)}}
.hero h1{{font-size:clamp(40px,6.2vw,72px);margin:20px 0 18px}}
.hero h1 span{{background:linear-gradient(90deg,var(--r),var(--r2));-webkit-background-clip:text;color:transparent}}
.hero .sub{{font-size:19px;margin:0 0 26px;max-width:560px}}
.checks{{list-style:none;padding:0;margin:0 0 30px;display:grid;gap:10px}}
.checks li{{display:flex;gap:10px;font-weight:700;color:#fff}}
.checks li:before{{content:"✓";flex:none;width:26px;height:26px;border-radius:8px;background:var(--r);color:#fff;font:900 15px/26px Inter;text-align:center}}
.vis{{position:relative;height:540px}}
.player{{position:absolute;right:0;top:20px;width:88%;background:var(--p);border:1px solid var(--line);border-radius:18px;padding:14px;box-shadow:0 30px 60px rgba(0,0,0,.5)}}
.player .scr{{aspect-ratio:16/9;border-radius:12px;background:linear-gradient(135deg,#2b0f1a,#1b1b2a);position:relative;overflow:hidden}}
.player .scr:after{{content:"▶";position:absolute;inset:0;display:grid;place-items:center;font-size:54px;color:#fff;text-shadow:0 0 30px rgba(255,46,77,.8)}}
.player .bar{{height:6px;border-radius:4px;background:#2a2a3d;margin:12px 0 8px;overflow:hidden}} .player .bar i{{display:block;width:72%;height:100%;background:var(--r)}}
.player .meta{{display:flex;justify-content:space-between;font:800 12px "JetBrains Mono";color:var(--dim)}}
.badge{{position:absolute;background:#fff;color:#0b0b12;border-radius:14px;padding:10px 14px;font-weight:800;box-shadow:0 10px 30px rgba(0,0,0,.4)}}
.badge small{{display:block;font:800 11px "JetBrains Mono";letter-spacing:.08em;color:#6b6b85}}
.badge b{{font:900 24px Inter}}
.b1{{right:-6px;top:250px}} .b2{{left:46%;top:-6px}}
.char{{position:absolute;left:0;bottom:0;width:min(330px,60%);filter:drop-shadow(0 0 30px rgba(255,46,77,.45))}}
.char img{{-webkit-mask-image:linear-gradient(#000 86%,transparent)}}
.bub{{position:absolute;left:3%;top:150px;z-index:2;background:#fff;color:#0b0b12;border-radius:20px;padding:12px 16px;font:800 18px/1.15 Inter;max-width:220px;box-shadow:6px 6px 0 var(--r)}}
.bub:after{{content:"";position:absolute;left:36px;bottom:-12px;width:22px;height:22px;background:#fff;transform:rotate(45deg)}}

.cta{{display:inline-flex;align-items:center;justify-content:center;gap:12px;text-decoration:none;color:#fff;font:900 20px Inter;text-transform:uppercase;letter-spacing:.01em;padding:20px 36px;border-radius:14px;background:linear-gradient(90deg,var(--r),var(--r2));box-shadow:0 12px 30px rgba(255,46,77,.4),inset 0 -4px 0 rgba(0,0,0,.2);transition:transform .12s,box-shadow .12s}}
.cta span{{font-size:24px;transition:transform .12s}} .cta:hover{{transform:translateY(-3px);box-shadow:0 18px 40px rgba(255,46,77,.55),inset 0 -4px 0 rgba(0,0,0,.2)}} .cta:hover span{{transform:translateX(4px)}}
.cta.big{{font-size:22px;padding:23px 42px}}
.safe{{display:flex;flex-wrap:wrap;gap:16px;margin-top:16px;font-size:14px;font-weight:700;color:var(--dim)}} .center .safe{{justify-content:center}}

.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:-40px;position:relative;z-index:2}}
.stat{{background:var(--p);border:1px solid var(--line);border-radius:18px;padding:22px 12px;text-align:center}}
.stat .n{{font:900 40px/1 Inter;color:#fff}} .stat .n span{{color:var(--r)}}
.stat .t{{font:800 12px "JetBrains Mono";letter-spacing:.08em;color:var(--dim);margin-top:8px}}

.dores{{display:grid;grid-template-columns:1fr 1fr;gap:12px;list-style:none;padding:0;margin:30px 0 0}}
.dores li{{display:flex;gap:12px;align-items:flex-start;background:var(--p);border:1px solid var(--line);border-radius:14px;padding:16px 18px;font-weight:700;color:#fff}}
.dores li:before{{content:"✕";flex:none;width:24px;height:24px;border-radius:7px;background:rgba(255,46,77,.15);color:var(--r);font:900 13px/24px Inter;text-align:center}}
.virada{{margin-top:34px;background:linear-gradient(135deg,#2b0f1a,#14141f 60%);border:1px solid #4a1f2c;border-radius:22px;padding:30px}}
.virada p{{font-size:19px;margin:0}} .virada b{{color:#fff}}

.pilares{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}}
.pl{{background:var(--p);border:1px solid var(--line);border-radius:20px;padding:26px}}
.pl .ic{{width:52px;height:52px;border-radius:14px;display:grid;place-items:center;font-size:26px;background:var(--p2);border:1px solid var(--line)}}
.pl h3{{font-size:22px;margin:14px 0 6px}} .pl p{{margin:0}}

.provas{{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}}
.vd{{display:grid;grid-template-columns:96px 1fr auto;gap:14px;align-items:center;background:var(--p);border:1px solid var(--line);border-radius:14px;padding:10px 14px 10px 10px;margin-bottom:10px}}
.vd .th{{aspect-ratio:16/9;border-radius:8px;background:linear-gradient(135deg,#ff2e4d,#ff7a45);display:grid;place-items:center;color:#fff;font-size:18px}}
.vd .vi b{{display:block;color:#fff;font-size:15px;line-height:1.3}} .vd .vi small{{color:var(--dim);font-size:13px}}
.vd .vn{{font:900 18px Inter;color:var(--y)}}

.mods{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:30px 0 40px}}
.md{{display:flex;gap:16px;background:var(--p);border:1px solid var(--line);border-radius:18px;padding:20px;transition:border-color .2s,transform .2s}}
.md:hover{{border-color:var(--r);transform:translateY(-3px)}}
.mn{{flex:none;font:900 15px "JetBrains Mono";color:var(--r);background:rgba(255,46,77,.12);border-radius:10px;width:44px;height:44px;display:grid;place-items:center}}
.md h3{{font-size:19px;margin:2px 0 6px}} .md p{{margin:0;font-size:15.5px;line-height:1.5}}

.prof{{display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;background:var(--p);border:1px solid var(--line);border-radius:26px;padding:34px}}
.prof .ph img{{width:100%;height:100%;object-fit:cover;object-position:top}}
.prof .ph{{width:220px;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#2b0f1a,#14141f);border:3px solid var(--r);overflow:hidden}}
.prof p{{margin:0 0 12px}}

.offer{{max-width:640px;margin:0 auto;background:linear-gradient(160deg,#1b1b2a,#14141f);border:2px solid var(--r);border-radius:28px;padding:36px 30px;text-align:center;box-shadow:0 30px 70px rgba(255,46,77,.18)}}
.offer ul{{text-align:left;list-style:none;padding:0;margin:22px 0 28px;display:grid;gap:10px}}
.offer li{{display:flex;gap:10px;font-weight:700;color:#fff}} .offer li:before{{content:"✓";color:var(--g);font-weight:900}}
.garantia{{display:flex;gap:18px;align-items:center;max-width:640px;margin:26px auto 0;background:var(--p);border:1px solid var(--line);border-radius:20px;padding:20px 24px}}
.garantia .sl{{flex:none;width:76px;height:76px;border-radius:50%;border:3px solid var(--g);display:grid;place-items:center;font:900 26px Inter;color:#fff;line-height:1}}
.garantia .sl small{{display:block;font:800 10px "JetBrains Mono"}}
.garantia p{{margin:0}} .garantia b{{color:#fff}}

.faq{{max-width:760px;margin:28px auto 0;display:grid;gap:12px}}
details{{background:var(--p);border:1px solid var(--line);border-radius:16px;padding:18px 22px}}
summary{{cursor:pointer;font-weight:800;font-size:18px;color:#fff;list-style:none;display:flex;justify-content:space-between;gap:12px}}
summary::-webkit-details-marker{{display:none}} summary:after{{content:"+";color:var(--r);font-size:26px;line-height:1}} details[open] summary:after{{content:"–"}}
details p{{margin:12px 0 0}}
footer{{border-top:1px solid var(--line);padding:34px 0 120px;text-align:center;font-size:13px;color:#6f6f89}} footer p{{max-width:760px;margin:0 auto 8px}}
.sticky{{position:fixed;left:0;right:0;bottom:0;z-index:50;padding:12px 16px calc(14px + env(safe-area-inset-bottom));background:rgba(11,11,18,.94);backdrop-filter:blur(8px);border-top:1px solid var(--line);display:none;transform:translateY(120%);transition:transform .25s}}
.sticky.on{{transform:none}} .sticky .cta{{width:100%;font-size:17px;padding:16px 20px}}
@media (max-width:860px){{
 .hero .grid,.provas,.mods,.dores,.pilares,.prof{{grid-template-columns:1fr}}
 .vis{{height:440px;order:-1}} .stats{{grid-template-columns:1fr 1fr}}
 .prof{{text-align:center}} .prof .ph{{margin:0 auto;width:180px}}
 section{{padding:60px 0}} .cta{{width:100%}} .sticky{{display:block}}
}}
</style></head><body>

<header class="hero"><div class="wrap grid">
 <div>
  <span class="pill"><i></i>CURSO · GROWTUBE PRO</span>
  <h1>Pare de postar no escuro e <span>faça seu canal crescer</span></h1>
  <p class="sub">O método que eu usei para levar meu canal a <b style="color:#fff">cerca de 30 mil inscritos e milhões de visualizações</b>, sem câmera cara, sem PC gamer e começando do zero.</p>
  <ul class="checks"><li>Títulos e miniaturas que fazem a pessoa clicar</li><li>Roteiro com objetivo e contexto, para ela ficar até o fim</li><li>Ritmo e edição que seguram a atenção</li></ul>
  {cta("Quero crescer no YouTube", "big")}
  <div class="safe"><span>🔒 Compra segura pela Hotmart</span><span>🛡️ 7 dias de garantia</span></div>
 </div>
 <div class="vis">
  <div class="player"><div class="scr"></div><div class="bar"><i></i></div><div class="meta"><span>▶ TENTANDO ME TORNAR…</span><span>NOVO VÍDEO</span></div></div>
  <div class="badge b2"><small>MEU MAIOR VÍDEO</small><b>1,1 mi</b> views</div>
  <div class="badge b1"><small>INSCRITOS</small><b>~30 mil</b></div>
  <div class="bub">Eu cresci <b style="color:#ff2e4d">do zero</b>. Você também pode.</div>
  <div class="char"><img src="{pers}" alt="Criador do curso"></div>
 </div>
</div></header>

<div class="wrap"><div class="stats">
 <div class="stat"><div class="n">~30<span>mil</span></div><div class="t">INSCRITOS</div></div>
 <div class="stat"><div class="n">1,1<span>mi</span></div><div class="t">NO MAIOR VÍDEO</div></div>
 <div class="stat"><div class="n">+10</div><div class="t">VÍDEOS COM +100 MIL</div></div>
 <div class="stat"><div class="n">8</div><div class="t">MÓDULOS</div></div>
</div></div>

<section><div class="wrap">
 <div class="center"><div class="k">◆ Isso acontece com você?</div><h2>Seus vídeos são ruins. <em>E eu sei exatamente por quê.</em></h2></div>
 <ul class="dores">{dores}</ul>
 <div class="virada"><p>E não é porque você não tem uma câmera boa, um PC gamer ou milhares de seguidores. É porque o vídeo <b>enrola</b>, demora para mostrar o que a pessoa queria ver quando clicou e não dá nenhum motivo para ela continuar assistindo. <b>Isso tem conserto. E é isso que eu te ensino.</b></p></div>
</div></section>

<section style="padding-top:20px"><div class="wrap">
 <div class="center"><div class="k">◆ O método</div><h2>Os 3 pilares de um <em>vídeo que cresce</em></h2></div>
 <div class="pilares">
  <div class="pl"><div class="ic">🎯</div><h3>Objetivo</h3><p>Todo vídeo precisa de um objetivo claro, que a pessoa entende no título e nos primeiros segundos. "Tentando me tornar o presidente do Brasil" já diz tudo.</p></div>
  <div class="pl"><div class="ic">🧩</div><h3>Contexto</h3><p>O que a pessoa precisa saber para se importar com a história. Sem contexto, ela não tem motivo para ficar.</p></div>
  <div class="pl"><div class="ic">⚡</div><h3>Ritmo</h3><p>Cortar o que não precisa, acabar com as pausas e fazer a história avançar o tempo todo. É aqui que a maioria erra.</p></div>
 </div>
</div></section>

<section style="padding-top:20px"><div class="wrap provas">
 <div>
  <div class="k">◆ Na prática</div>
  <h2>Não é teoria. <em>São os meus números.</em></h2>
  <p class="lead">Meu canal de games cresceu com uma série simples e repetível: "Tentando me tornar…". Cada vídeo tem um objetivo claro, um contexto rápido e ritmo do começo ao fim. Esses são alguns dos resultados:</p>
  <div style="margin-top:26px">{cta("Quero aprender esse método")}</div>
 </div>
 <div>{vids}</div>
</div></section>

<section style="padding-top:20px"><div class="wrap">
 <div class="center"><div class="k">◆ O que tem dentro</div><h2>8 módulos, <em>do zero ao crescimento</em></h2>
 <p class="lead">Tudo o que eu aprendi errando, testando e acertando, organizado na ordem certa.</p></div>
 <div class="mods">{mods}</div>
 <div class="center">{cta("Quero acessar os 8 módulos")}</div>
</div></section>

<section style="padding-top:20px"><div class="wrap">
 <div class="prof">
  <div class="ph"><img src="{pers}" alt="Criador do curso"></div>
  <div>
   <div class="k">◆ Quem vai te ensinar</div>
   <h2 style="font-size:34px">Prazer, eu sou o criador do GrowTube Pro</h2>
   <p>Eu tenho um canal de jogos mobile e simuladores de vida com cerca de 30 mil inscritos e milhões de visualizações. Não comecei com equipamento caro nem com público: comecei errando, como quase todo mundo.</p>
   <p>Testando vídeo atrás de vídeo, descobri que o que faz um canal crescer não é sorte, e sim objetivo, contexto, ritmo e uma série que o público reconhece. No GrowTube Pro eu mostro exatamente como eu faço.</p>
  </div>
 </div>
</div></section>

<section id="oferta"><div class="wrap">
 <div class="offer">
  <div class="k">◆ Acesso completo</div>
  <h2 style="font-size:36px">GrowTube Pro</h2>
  <ul>
   <li>8 módulos: do nicho à monetização</li>
   <li>O método objetivo, contexto e ritmo</li>
   <li>Títulos, miniaturas e roteiros na prática</li>
   <li>Como ler as estatísticas do YouTube Studio</li>
   <li>Exemplos reais do meu canal</li>
  </ul>
  {cta("Quero meu acesso agora", "big")}
  <div class="safe"><span>🔒 Pagamento seguro Hotmart</span><span>📩 Acesso enviado por e-mail</span></div>
 </div>
 <div class="garantia"><div class="sl">7<small>DIAS</small></div><p><b>Garantia de 7 dias.</b> Entre, assista às aulas e aplique no seu canal. Se achar que não é para você, peça o reembolso direto pela Hotmart.</p></div>
</div></section>

<section style="padding-top:20px"><div class="wrap">
 <div class="center"><div class="k">◆ Dúvidas</div><h2>Perguntas <em>frequentes</em></h2></div>
 <div class="faq">{faq}</div>
 <div class="center" style="margin-top:42px">{cta("Começar agora")}</div>
</div></section>

<footer><div class="wrap">
 <p>© 2026 GrowTube Pro. Produto digital vendido e entregue pela Hotmart.</p>
 <p>Os resultados dependem do esforço, da constância e do nicho de cada pessoa. Os números mostrados são do canal do criador do curso e não representam garantia de resultado. Este curso não é afiliado, patrocinado nem aprovado pelo YouTube ou pelo Google.</p>
</div></footer>
<div class="sticky" id="sticky">{cta("Quero crescer no YouTube")}</div>
<script>(function(){{var s=document.getElementById('sticky'),h=document.querySelector('.hero');function u(){{try{{s.classList.toggle('on',window.scrollY>h.offsetHeight*0.8)}}catch(e){{}}}}window.addEventListener('scroll',u,{{passive:true}});u();}})();</script>
</body></html>"""
    out = os.path.join(HERE, "index.html")
    open(out, "w", encoding="utf-8").write(html)
    print("OK", out, f"{len(html) / 1024:.0f} KB", html.count(CHECKOUT), "links")


if __name__ == "__main__":
    main()
