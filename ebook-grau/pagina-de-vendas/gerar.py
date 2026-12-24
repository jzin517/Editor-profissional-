#!/usr/bin/env python3
"""Página de vendas de "Grana no Grau" (index.html único, imagens e fontes embutidas).

Uso: python3 ebook-grau/pagina-de-vendas/gerar.py [LINK_DO_CHECKOUT] [PRECO]
Ex.: python3 ebook-grau/pagina-de-vendas/gerar.py https://pay.hotmart.com/XXXX "14,99"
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
import arte  # noqa: E402

CHECKOUT = sys.argv[1] if len(sys.argv) > 1 else "https://pay.hotmart.com/SEU-LINK-AQUI"
PRECO = sys.argv[2] if len(sys.argv) > 2 else "11,90"
PDF = os.path.join(BOOK, "dist", "Grana-no-Grau.pdf")


def page_img(n, width=520):
    out = os.path.join(HERE, f"_p{n}")
    subprocess.run(["pdftoppm", "-r", "200", "-png", "-f", str(n), "-l", str(n), "-singlefile", PDF, out], check=True, stderr=subprocess.DEVNULL)
    img = Image.open(out + ".png").convert("RGB")
    os.remove(out + ".png")
    img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=80, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def font(name):
    return "data:font/ttf;base64," + base64.b64encode(open(os.path.join(BOOK, "fonts", name), "rb").read()).decode()


def page_num(marker):
    """Página do PDF onde aparece um texto (para achar as aberturas certas)."""
    n = int(subprocess.check_output(["pdfinfo", PDF]).decode().split("Pages:")[1].split()[0])
    for i in range(4, n + 1):
        t = subprocess.check_output(["pdftotext", "-f", str(i), "-l", str(i), PDF, "-"]).decode("utf-8", "ignore")
        if marker.upper() in " ".join(t.upper().split()):
            return i
    return 1


def main():
    capa = page_img(1, 620)
    previas = [(page_num(m), legenda) for m, legenda in [
        ("Do que mais dá grana", "O ranking da grana"),
        ("LEGENDA", "O mapa explicado"),
        ("TITANIC 2025", "Todas as motos e preços"),
        ("Tomar moto: o corre completo", "Passo a passo do corre"),
        ("O modo online vai chegar", "Teorias do futuro"), ("LINHA DO TEMPO DAS ATUALIZAÇÕES", "Linha do tempo"),
    ]]
    previas_h = "".join(f'<figure><img src="{page_img(n)}" alt="{l}" loading="lazy"><figcaption>{l}</figcaption></figure>' for n, l in previas)

    partes = [
        ("01", "Primeiros passos", "Seus primeiros 30 minutos e cada app do celular explicado."),
        ("02", "O mapa explicado", "O que cada símbolo quer dizer e onde fica cada lugar importante."),
        ("03", "Missões em ordem", "Quanto cada uma paga e quais te dão moto de graça."),
        ("04", "As motos", "Todas as motos, preços e o ranking das mais rápidas."),
        ("05", "Oficina e ajustes", "Dinamômetro, Molejo e o ajuste do Gás e Freio que muda o grau."),
        ("06", "Manobras e grau", "Como segurar o grau, zerinho, cruzar a perna e desafios pra treinar."),
        ("07", "Grana no grau", "O ranking das formas mais fáceis de fazer dinheiro, com passo a passo."),
        ("08", "Polícia e multas", "Estrelas, ROCAM, blitz, radar e como fugir de verdade."),
        ("09", "Parceiro e estilo", "Garupa, roupas, modo foto e drone."),
        ("10", "Segredos", "As 5 chaves escondidas, a loja do MotocaLoko e curiosidades."),
        ("11", "Extras", "Golpes pra evitar, tabela rápida e checklist 100% do Grau."),
        ("12", "Arquivo do grau", "Linha do tempo das atualizações, glossário, calculadora da lavagem, quiz e fichas."),
        ("13", "Teorias do futuro", "Modo online, novas profissões, suborno e mais. Tudo marcado como palpite."),
    ]
    partes_h = "".join(f'<div class="pt"><span class="n">{n}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for n, t, d in partes)

    ranking = [("1", "Tomar moto + desmanche ou Rolo", "●●●●●", "suj"), ("2", "Caixa eletrônico com C4", "●●●●○", "suj"),
               ("3", "Policial", "●●●○○", "lim"), ("4", "Entregador", "●●●○○", "lim"), ("5", "Leilão + revenda", "●●●○○", "lim"), ("6", "Ubra Moto e bicos", "●●○○○", "lim")]
    rank_h = "".join(f'<div class="rk"><span class="pos">{p}</span><b>{t}</b><span class="g">{g}</span><span class="tg {c}">{"SUJO" if c == "suj" else "LIMPO"}</span></div>' for p, t, g, c in ranking)
    rank_h = rank_h.replace('<div class="rk"><span class="pos">2', '<div class="rk blur"><span class="pos">2', 1)

    icones = "".join(f'<span title="{n}">{arte.ic(n, 38)}</span>' for n in ["casa", "posto", "oficina", "desmanche", "mercado", "autoescola", "policia", "caixa", "entrega", "eletricista", "missao", "grau"])
    motos_h = "".join(f'<div class="mcard">{arte.moto(t, c, 230)}<b>{n}</b><span>{p}</span></div>' for t, c, n, p in [
        ("pop", "#dc2626", "PP110", "grátis"), ("trail", "#64748b", "IX450", "missão"), ("naked", "#374151", "NT-07", "R$ 14.000"),
        ("esportiva", "#dc2626", "TG660", "R$ 15.000"), ("bigtrail", "#b91c1c", "BM1250", "R$ 25.000"), ("esportiva", "#ff7a00", "MS-V4", "R$ 30.000")])

    faq = [
        ("Como recebo o e-book?", "Assim que o pagamento é aprovado, a Hotmart manda o acesso pro seu e-mail. É um PDF que você baixa e guarda pra sempre."),
        ("Dá pra ler no celular?", "Sim. O livro foi feito no formato de bolso, pensado pra ler no celular, até com o jogo aberto do lado."),
        ("Serve pra quem tá começando?", "Serve demais. Tem o passo a passo dos primeiros 30 minutos e um plano do zero até a primeira moto boa. E quem já joga acha o ranking da grana, os segredos e os ajustes."),
        ("Tem código de dinheiro infinito ou APK?", "Não, e o livro explica por que isso é golpe. Aqui é estratégia de verdade, dentro do jogo, sem mod e sem risco pro seu celular ou pro seu save."),
        ("E se o jogo atualizar?", "As mecânicas principais continuam valendo. Preços e recompensas podem mudar com atualização, e o livro avisa isso onde importa."),
        ("É um guia oficial do Projeto Grau 2?", "Não. É um guia independente, feito por fã, sem ligação com os criadores do jogo. Os desenhos foram feitos do zero."),
    ]
    faq_h = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    cta = lambda t, c="": f'<a class="cta {c}" href="{CHECKOUT}">{t}<span>→</span></a>'
    zebra = '<div class="zebra"></div>'

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Grana no Grau: o guia não oficial do Projeto Grau 2</title>
<meta name="description" content="Dinheiro, mapa, missões, motos, polícia, segredos e teorias: o guia não oficial pra parar de rodar perdido no Projeto Grau 2.">
<style>
@font-face{{font-family:Teko;src:url({font("Teko-700.ttf")});font-weight:700}}
@font-face{{font-family:Barlow;src:url({font("Barlow-Condensed-700.ttf")});font-weight:700}}
@font-face{{font-family:Barlow;src:url({font("Barlow-Condensed-900.ttf")});font-weight:900}}
:root{{--bg:#111318;--p:#1a1d24;--line:#2b303b;--t:#d9dde6;--dim:#9aa1b0;--or:#ff7a00;--y:#ffc400;--tl:#18c5b0;--g:#22c55e}}
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}}
html,body{{overflow-x:hidden}} body{{margin:0;background:var(--bg);color:var(--t);font:400 17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 22px}}
h1,h2,h3{{font-family:Teko,Impact,sans-serif;font-weight:700;text-transform:uppercase;color:#fff;margin:0;line-height:.92}}
h2{{font-size:52px;margin:6px 0 18px}} h2 em{{font-style:normal;color:var(--or)}}
.k{{font:900 14px Barlow,sans-serif;letter-spacing:.24em;color:var(--or);text-transform:uppercase}}
section{{padding:78px 0}} .center{{text-align:center}} .lead{{font-size:19px;max-width:720px;color:#c5cad4}} .center .lead{{margin:0 auto}}
b{{color:#fff}}
.zebra{{height:22px;background:repeating-linear-gradient(-45deg,var(--y) 0 18px,#111318 18px 36px);transform:rotate(-1.2deg) scaleX(1.05);opacity:.9}}
.top{{background:var(--or);color:#111;text-align:center;font:900 14px Barlow,sans-serif;letter-spacing:.12em;padding:9px 12px;text-transform:uppercase}}
.hero{{position:relative;overflow:hidden;padding:64px 0 70px;background:radial-gradient(circle at 75% 45%,#3a2208,#111318 60%)}}
.hero .wrap{{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center}}
.hero .tag{{display:inline-block;font:900 13px Barlow,sans-serif;letter-spacing:.2em;color:var(--tl);border:1px solid #1d5f57;padding:5px 12px;border-radius:30px;margin-bottom:18px}}
.hero h1{{font-size:96px;line-height:.82}} .hero h1 span{{display:block;color:var(--or);transform:skewX(-8deg);transform-origin:left}}
.hero .lead{{margin:22px 0 26px}}
.cover{{position:relative}} .cover img{{width:100%;border-radius:10px;box-shadow:0 30px 60px rgba(0,0,0,.6),0 0 0 1px #2b303b;transform:rotate(2.5deg)}}
.cover .sticker{{position:absolute;left:-22px;bottom:30px;background:var(--y);color:#111;font:900 15px/1.1 Barlow,sans-serif;text-transform:uppercase;padding:12px 16px;transform:rotate(-6deg);box-shadow:0 10px 24px rgba(0,0,0,.5)}}
.cover .sticker b{{color:#111;font:700 34px/1 Teko,sans-serif;display:block}}
.cta{{display:inline-flex;align-items:center;gap:14px;background:var(--or);color:#111;text-decoration:none;font:700 30px/1 Teko,sans-serif;text-transform:uppercase;padding:16px 30px 12px;clip-path:polygon(4% 0,100% 0,96% 100%,0 100%);transition:.15s;box-shadow:0 10px 30px rgba(255,122,0,.35)}}
.cta:hover{{background:var(--y);transform:translateY(-2px)}} .cta span{{font-size:34px}} .cta.big{{font-size:36px;padding:20px 44px 15px}}
.safe{{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:16px;font-size:14px;color:var(--dim)}}
.pain{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}}
.pain div{{background:var(--p);border:1px solid var(--line);border-left:4px solid #ff3b3b;border-radius:6px;padding:18px 20px;font-size:16px}}
.pain b{{display:block;font:700 24px/1 Teko,sans-serif;text-transform:uppercase;margin-bottom:6px}}
.icons{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:26px 0 8px}}
.rank{{max-width:700px;margin:30px auto 0;display:grid;gap:10px}}
.rk{{display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,#20242c,#171a20);border:1px solid var(--line);border-radius:6px;padding:10px 16px 10px 0;overflow:hidden}}
.rk .pos{{flex:none;width:58px;align-self:stretch;display:flex;align-items:center;justify-content:center;background:var(--or);color:#111;font:700 40px/1 Teko,sans-serif;clip-path:polygon(0 0,100% 0,80% 100%,0 100%)}}
.rk b{{flex:1;font:700 25px/1 Teko,sans-serif;text-transform:uppercase}} .rk .g{{color:var(--y);letter-spacing:2px;font-size:14px}}
.rk .tg{{font:900 11px Barlow,sans-serif;letter-spacing:.12em;padding:3px 8px;border-radius:3px}} .tg.suj{{background:#3b2a12;color:#f59e0b}} .tg.lim{{background:#12301d;color:var(--g)}}
.rk.blur ~ .rk b{{filter:blur(5px)}} .lock{{text-align:center;color:var(--dim);font-size:15px;margin-top:12px}}
.parts{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:32px}}
.pt{{display:flex;gap:14px;background:var(--p);border:1px solid var(--line);border-radius:6px;padding:16px 18px}}
.pt .n{{font:700 44px/.8 Teko,sans-serif;color:var(--or)}} .pt h3{{font-size:25px;margin-bottom:4px}} .pt p{{margin:0;font-size:15px;color:var(--dim);line-height:1.45}}
.motos{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:30px}}
.mcard{{background:var(--p);border:1px solid var(--line);border-radius:8px;padding:6px 14px 14px;text-align:center}}
.mcard svg{{width:100%;height:auto}} .mcard b{{display:block;font:700 28px/1 Teko,sans-serif}} .mcard span{{font:900 13px Barlow,sans-serif;color:var(--y);letter-spacing:.08em}}
.prev{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:32px}}
.prev figure{{margin:0}} .prev img{{width:100%;border-radius:8px;box-shadow:0 18px 40px rgba(0,0,0,.55),0 0 0 1px #2b303b}}
.prev figcaption{{text-align:center;font:700 22px Teko,sans-serif;text-transform:uppercase;color:#fff;margin-top:10px}}
.voz{{max-width:780px;margin:0 auto;background:#1d1729;border:1px solid #3a2a55;border-radius:10px;padding:28px 32px;font-size:18px}}
.voz .k{{color:#b07cff}}
.offer{{max-width:640px;margin:0 auto;background:linear-gradient(160deg,#22262f,#15171c);border:2px solid var(--or);border-radius:14px;padding:36px 34px;text-align:center;box-shadow:0 0 70px rgba(255,122,0,.18)}}
.offer ul{{text-align:left;list-style:none;padding:0;margin:20px 0 24px}} .offer li{{padding:8px 0 8px 30px;border-bottom:1px solid var(--line);position:relative}}
.offer li:before{{content:"✔";position:absolute;left:4px;color:var(--g);font-weight:900}}
.price{{font:700 26px Teko,sans-serif;color:var(--dim);text-transform:uppercase}} .price b{{display:block;font-size:92px;line-height:.9;color:#fff}} .price b small{{font-size:40px}}
.faq{{max-width:760px;margin:28px auto 0;display:grid;gap:12px}}
details{{background:var(--p);border:1px solid var(--line);border-radius:8px;padding:16px 20px}} summary{{cursor:pointer;font:700 24px Teko,sans-serif;text-transform:uppercase;color:#fff;list-style:none}}
summary:after{{content:"+";float:right;color:var(--or)}} details[open] summary:after{{content:"–"}} details p{{margin:10px 0 0;color:#c5cad4}}
footer{{border-top:1px solid var(--line);padding:30px 0 90px;font-size:13px;color:#7b8291;text-align:center}}
.sticky{{display:none;position:fixed;left:0;right:0;bottom:0;padding:10px 14px;background:rgba(17,19,24,.94);border-top:1px solid var(--line);z-index:9}} .sticky .cta{{width:100%;justify-content:center;font-size:26px}}
@media(max-width:860px){{
 h2{{font-size:40px}} .hero{{padding:40px 0 50px}} .hero .wrap{{grid-template-columns:1fr}} .hero h1{{font-size:72px}}
 .cover{{max-width:330px;margin:10px auto 0}} .pain,.parts,.motos,.prev{{grid-template-columns:1fr}} .motos{{grid-template-columns:1fr 1fr}}
 .prev{{grid-template-columns:1fr 1fr}} section{{padding:56px 0}} .cta{{width:100%;justify-content:center}} .sticky{{display:block}} .rk b{{font-size:21px}}
}}
</style></head><body>
<div class="top">🏍️ Guia não oficial · Projeto Grau 2 · acesso imediato</div>

<header class="hero"><div class="wrap">
 <div>
  <span class="tag">GUIA NÃO OFICIAL · PROJETO GRAU 2</span>
  <h1>Grana<span>no grau</span></h1>
  <p class="lead">Para de rodar perdido. <b>Dinheiro, mapa, missões, motos, polícia, segredos e teorias</b>: tudo o que eu queria que alguém tivesse me falado quando eu comecei a jogar.</p>
  {cta("Quero meu guia")}
  <div class="safe"><span>📱 PDF pra ler no celular</span><span>📄 73 páginas</span><span>🔒 Pagamento seguro Hotmart</span></div>
 </div>
 <div class="cover"><img src="{capa}" alt="Capa do e-book Grana no Grau"><div class="sticker">Ranking<b>da grana</b></div></div>
</div></header>
{zebra}

<section><div class="wrap center">
 <div class="k">◆ Já passou por isso?</div>
 <h2>Abriu o jogo, deu um grau… <em>e ficou perdido.</em></h2>
 <div class="pain">
  <div><b>Sem grana</b>Rodando pra lá e pra cá sem saber o que realmente dá dinheiro.</div>
  <div><b>Mapa confuso</b>Um monte de símbolo e você sem saber o que é posto, desmanche ou Mercado Negro.</div>
  <div><b>Polícia do nada</b>Perdeu moto, tomou multa de R$ 3.000 e nem entendeu por quê.</div>
 </div>
</div></section>

<section style="padding-top:10px"><div class="wrap center">
 <div class="k">◆ O coração do livro</div>
 <h2>O ranking <em>da grana</em></h2>
 <p class="lead">Das formas mais fáceis de fazer dinheiro até os bicos, com passo a passo, risco e se o dinheiro sai <b>limpo</b> ou <b>sujo</b>.</p>
 <div class="rank">{rank_h}</div>
 <p class="lock">🔒 O passo a passo completo de cada um tá dentro do livro.</p>
</div></section>

<section style="padding-top:10px"><div class="wrap center">
 <div class="k">◆ O mapa explicado</div>
 <h2>Cada símbolo, <em>sem mistério</em></h2>
 <p class="lead">Casa, posto, oficina, desmanche, Mercado Negro, autoescola, delegacia, caixa eletrônico… você vai saber o que é cada lugar e pra que ele serve.</p>
 <div class="icons">{icones}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap center">
 <div class="k">◆ Garagem</div>
 <h2>Todas as motos, <em>preço e ranking</em></h2>
 <p class="lead">Quais você pega de graça por missão, quanto custam as da loja e quais são as mais rápidas.</p>
 <div class="motos">{motos_h}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="center"><div class="k">◆ Dá uma olhada</div><h2>Por <em>dentro</em> do livro</h2></div>
 <div class="prev">{previas_h}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="center"><div class="k">◆ 13 partes</div><h2>Tudo que <em>tem aqui dentro</em></h2></div>
 <div class="parts">{partes_h}</div>
 <div class="center" style="margin-top:36px">{cta("Quero o guia completo")}</div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="voz"><div class="k">◆ Papo reto</div>
 <p>Esse guia não é aquele monte de informação jogada. Eu joguei, testei, caí, perdi moto pra polícia, tomei multa e fui anotando tudo, do jeito que eu falo nos meus vídeos.</p>
 <p style="margin-bottom:0"><b>Não existe código de dinheiro infinito.</b> Quem fica rico no jogo é quem entende o sistema. E esse livro te mostra o sistema inteiro.</p></div>
</div></section>

<section id="oferta" style="padding-top:10px"><div class="wrap">
 <div class="offer">
  <div class="k" style="color:var(--y)">◆ Acesso completo</div>
  <h2 style="font-size:46px;margin-bottom:6px">Grana no Grau</h2>
  <ul>
   <li>E-book completo em PDF com 73 páginas</li>
   <li>Ranking das 6 formas de fazer grana, com passo a passo</li>
   <li>Mapa e símbolos explicados</li>
   <li>Missões em ordem e todas as motos com preço</li>
   <li>Polícia, multas, oficina, grau e segredos</li>
   <li>Checklist 100% do Grau + teorias do futuro</li>
  </ul>
  <div class="price">Por apenas<b><small>R$</small> {PRECO}</b></div>
  <div style="margin-top:22px">{cta("Quero meu acesso agora", "big")}</div>
  <div class="safe" style="justify-content:center"><span>🔒 Pagamento seguro Hotmart</span><span>📩 Acesso enviado por e-mail</span></div>
 </div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="center"><div class="k">◆ Dúvidas</div><h2>Perguntas <em>frequentes</em></h2></div>
 <div class="faq">{faq_h}</div>
 <div class="center" style="margin-top:42px">{cta("Bora fazer grana no grau")}</div>
</div></section>

{zebra}
<footer><div class="wrap">
 <p>Grana no Grau é um guia <b>não oficial</b>, feito por fã. Não tem ligação com os desenvolvedores ou distribuidores do Projeto Grau 2. Os nomes citados pertencem aos seus donos e aparecem só para identificar o assunto. Todas as ilustrações foram criadas para este guia.</p>
 <p>Roubo, fuga e afins são mecânicas fictícias do jogo. Na vida real: capacete, habilitação e respeito no trânsito.</p>
</div></footer>
<div class="sticky">{cta("Quero meu guia")}</div>
</body></html>"""
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
    print("OK", os.path.getsize(os.path.join(HERE, "index.html")) // 1024, "KB ·", CHECKOUT, "· R$", PRECO)


if __name__ == "__main__":
    main()
