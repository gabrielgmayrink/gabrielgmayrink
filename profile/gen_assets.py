"""Gera o visual fixo (cabeçalho, botões, projetos, stack) e o README.md."""
from html import escape

import config as c
from simbolos import ESTILO_SIMBOLOS, simbolo
from svg import PARADO, PASTA, chips, degrade, documento, largura, quebrar, salvar, texto

ESTILO_CABECALHO = """
.pk{offset-rotate:0deg;animation:pk 4.8s cubic-bezier(.45,0,.55,1) infinite;opacity:0}
@keyframes pk{0%{offset-distance:0%;opacity:0}6%{opacity:1}34%{offset-distance:100%;opacity:1}38%,100%{offset-distance:100%;opacity:0}}
.anel{transform-box:fill-box;transform-origin:center;animation:anel 2.4s ease-out 1.5s infinite;opacity:0}
@keyframes anel{0%{opacity:.7;transform:scale(1)}70%,100%{opacity:0;transform:scale(1.22,1.5)}}
.borda{stroke-dasharray:70 30;animation:borda 5s linear infinite}
@keyframes borda{to{stroke-dashoffset:-100}}
.barra{transform-box:fill-box;transform-origin:bottom;animation:barra 2.4s ease-in-out infinite alternate}
@keyframes barra{from{transform:scaleY(.3)}}
.o{animation:o 2.4s ease-in-out infinite}
@keyframes o{50%{opacity:.35}}
.bl{animation:bl 14s ease-in-out infinite alternate}
@keyframes bl{to{transform:translate(-90px,40px)}}
.br{animation:br 5s ease-in-out infinite}
@keyframes br{50%{opacity:.1}}
"""

ESTILO_CARTAO = """
.luz{transform:translateX(-260px);animation:luz 8s ease-in-out infinite}
@keyframes luz{0%,55%{transform:translateX(-260px)}85%,100%{transform:translateX(700px)}}
.o{animation:o 2.4s ease-in-out infinite}
@keyframes o{50%{opacity:.3}}
"""

ESTILO_DESTAQUE = ESTILO_CARTAO.replace("700px", "1200px") + """
.mapa{animation:mapa 16s ease-in-out infinite alternate}
@keyframes mapa{to{transform:translate(-14px,9px)}}
.flutua{animation:flutua 5s ease-in-out infinite}
@keyframes flutua{50%{transform:translateY(-6px)}}
.digita{animation:digita 9s steps(21,end) infinite}
@keyframes digita{0%,6%{transform:scaleX(0)}30%,100%{transform:none}}
.senha{animation:senha 9s infinite}
@keyframes senha{0%,38%{opacity:0}40%,100%{opacity:1}}
.aperta{transform-box:fill-box;transform-origin:center;animation:aperta 9s ease-in-out infinite}
@keyframes aperta{0%,68%,78%,100%{transform:none}73%{transform:scale(.95)}}
.onda{animation:onda 9s ease-out infinite;opacity:0}
@keyframes onda{0%,73%{opacity:0;stroke-width:0}75%{opacity:.5;stroke-width:1}90%,100%{opacity:0;stroke-width:14}}
"""


def fundo_vivo(t, w, h, raio):
    defs = (
        degrade(t, vivo=True)
        + f'<radialGradient id="b1"><stop stop-color="{t["a2"]}" stop-opacity="{t["brilho"] * 1.5:.2f}"/>'
          f'<stop offset="1" stop-color="{t["a2"]}" stop-opacity="0"/></radialGradient>'
        + f'<radialGradient id="b2"><stop stop-color="{t["a1"]}" stop-opacity="{t["brilho"]}"/>'
          f'<stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>'
        + '<pattern id="gr" width="40" height="40" patternUnits="userSpaceOnUse">'
          f'<path d="M40 0H0V40" fill="none" stroke="{t["linha"]}" stroke-opacity=".45"/></pattern>'
        + f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{raio}"/></clipPath>'
    )
    # Pontos de luz nos cruzamentos da grade
    pontos = [(p * 40 % w, (p * 7 % (h // 40)) * 40 + 40) for p in (3, 8, 12, 17, 25, 31, 38)]
    brilhos = "".join(f'<circle class="br" style="animation-delay:-{i * .7:.1f}s" cx="{x}" cy="{y}" r="1.8" fill="{t["a1"]}"/>'
                      for i, (x, y) in enumerate(pontos))
    corpo = (
        f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{t["fundo"]}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#gr)"/>{brilhos}'
        f'<ellipse class="bl" cx="{w * .85:g}" cy="20" rx="{w * .5:g}" ry="240" fill="url(#b1)"/>'
        f'<ellipse cx="0" cy="{h}" rx="{w * .5:g}" ry="220" fill="url(#b2)"/></g>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{raio}" fill="none" stroke="{t["linha"]}"/>'
    )
    return defs, corpo


def pipeline(t, xs, ys, nw, nh):
    """Entradas -> processamento -> saídas, com pacotes percorrendo as linhas."""
    ya, ym, yb = ys
    folga = (xs[1] - xs[0] - nw) * .55
    entradas = [f"M{xs[0] + nw} {y}C{xs[0] + nw + folga:g} {y} {xs[1] - folga:g} {ym} {xs[1]} {ym}" for y in (ya, yb)]
    saidas = [f"M{xs[1] + nw} {ym}C{xs[1] + nw + folga:g} {ym} {xs[2] - folga:g} {y} {xs[2]} {y}" for y in (ya, yb)]
    s = [f'<path d="{d}" fill="none" stroke="{t["linha"]}" stroke-width="2"/>' for d in entradas + saidas]
    for i, d in enumerate(entradas + saidas):
        base = (i % 2) * 1.2 + (1.7 if i > 1 else 0)
        for repete in (0, 2.4):
            s.append(f'<rect class="pk" x="-5" y="-5" width="10" height="10" rx="3" fill="{t["a1"] if i < 2 else t["a3"]}" '
                     f'style="offset-path:path(\'{d}\');animation-delay:{base + repete:.1f}s"/>')

    def caixa(x, y, nome, extra=""):
        return (f'<rect x="{x}" y="{y - nh / 2:g}" width="{nw}" height="{nh}" rx="13" fill="{t["cartao"]}" stroke="{t["linha"]}" '
                f'stroke-width="1.2"/>{extra}' + texto(x + nw / 2, y + 5, nome, 14, t["texto"], 500, 'text-anchor="middle"'))

    for y, nome in zip((ya, yb), c.PIPELINE["entradas"]):
        s.append(caixa(xs[0], y, nome))
    x, y = xs[1], ym - nh / 2
    s.append(f'<rect class="anel" x="{x}" y="{y:g}" width="{nw}" height="{nh}" rx="13" fill="none" stroke="{t["a1"]}" stroke-width="1.5"/>'
             f'<rect x="{x}" y="{y:g}" width="{nw}" height="{nh}" rx="13" fill="{t["cartao"]}" stroke="{t["linha"]}" stroke-width="2"/>'
             f'<rect class="borda" x="{x}" y="{y:g}" width="{nw}" height="{nh}" rx="13" fill="none" stroke="url(#g)" stroke-width="2.4" pathLength="100"/>')
    s.append(texto(x + nw / 2, ym + 5, c.PIPELINE["centro"], 14, t["texto"], 700, 'text-anchor="middle"'))
    for y, nome in zip((ya, yb), c.PIPELINE["saidas"]):
        s.append(caixa(xs[2], y, nome))
    # Indicador que se mexe embaixo da última saída
    for i, alt in enumerate((10, 16, 12, 20, 15)):
        s.append(f'<rect class="barra" style="animation-delay:-{i * .55:.2f}s" x="{xs[2] + nw / 2 - 22 + i * 9:g}" '
                 f'y="{yb + nh / 2 + 28 - alt:g}" width="6" height="{alt}" rx="2" fill="{t["a3"]}"/>')
    return "".join(s)


def marca(t, x, y, areas=True):
    s = (f'<rect x="{x}" y="{y}" width="40" height="40" rx="11" fill="{t["a1"]}"/>'
         + texto(x + 20, y + 26, c.MONOGRAMA, 16, t["sobre_a"], 800, 'text-anchor="middle"'))
    return s + (texto(x + 54, y + 25, c.AREAS, 12, t["a1"], 700, 'xml:space="preserve"') if areas else "")


def situacao(t, direita, y):
    lw = largura(c.STATUS, 12.5) + 40
    return (f'<rect x="{direita - lw:.1f}" y="{y}" width="{lw:.1f}" height="32" rx="16" fill="{t["cartao"]}" stroke="{t["linha"]}"/>'
            f'<circle class="o" cx="{direita - lw + 17:.1f}" cy="{y + 16}" r="4" fill="{t["a3"]}"/>'
            + texto(round(direita - lw + 28, 1), y + 20.5, c.STATUS, 12.5, t["suave"]))


def nome_grande(t, x, y, tam):
    return "".join(texto(x, y + i * tam * .97, parte, tam, "url(#g)" if i else t["texto"], 800, 'letter-spacing="-2.5"')
                   for i, parte in enumerate(c.NOME))


TITULO = " ".join(c.NOME) + ": " + c.SLOGAN


def cabecalho(t):
    w, h = 880, 320
    defs, corpo = fundo_vivo(t, w, h, 22)
    slogan = "".join(texto(36, 252 + i * 25, l, 17, t["suave"]) for i, l in enumerate(quebrar(c.SLOGAN, 17, 350)))
    corpo += (marca(t, 36, 32) + nome_grande(t, 33, 144, 68) + slogan + situacao(t, 844, 36)
              + pipeline(t, (430, 585, 740), (118, 175, 232), 104, 46))
    return documento(w, h, TITULO, corpo, defs, ESTILO_CABECALHO + PARADO)


def cabecalho_celular(t):
    w, h = 420, 470
    defs, corpo = fundo_vivo(t, w, h, 22)
    slogan = "".join(texto(26, 236 + i * 24, l, 17, t["suave"]) for i, l in enumerate(quebrar(c.SLOGAN, 17, 370)))
    corpo += (marca(t, 26, 24, areas=False) + situacao(t, 396, 28) + nome_grande(t, 23, 134, 64) + slogan
              + pipeline(t, (26, 161, 296), (314, 362, 410), 98, 44))
    return documento(w, h, TITULO, corpo, defs, ESTILO_CABECALHO + PARADO)


def botao(rotulo, destaque):
    def desenhar(t):
        w = round(largura(rotulo, 14, True) + 40)
        fundo, cor, borda = (t["a1"], t["sobre_a"], t["a1"]) if destaque else (t["cartao"], t["texto"], t["linha"])
        return documento(w, 40, rotulo,
                         f'<rect x=".5" y=".5" width="{w - 1}" height="39" rx="12" fill="{fundo}" stroke="{borda}"/>'
                         + texto(w / 2, 25, rotulo, 14, cor, 600, 'text-anchor="middle"'))
    return desenhar


def moldura(t, w, h, atraso=0):
    """Fundo do cartão, com uma luz que atravessa de tempos em tempos."""
    defs = (f'<clipPath id="c"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18"/></clipPath>'
            f'<linearGradient id="l"><stop stop-color="{t["a1"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["a1"]}" '
            f'stop-opacity="{t["brilho"] * .7:.2f}"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></linearGradient>')
    corpo = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t["cartao"]}" stroke="{t["linha"]}"/>'
             f'<g clip-path="url(#c)"><g class="luz" style="animation-delay:{atraso:.1f}s">'
             f'<path d="M60 0H240L180 {h}H0z" fill="url(#l)"/></g></g>')
    return defs, corpo


def selo(t, direita, y, rotulo):
    vivo = rotulo in c.SELOS_VIVOS
    w = largura(rotulo, 11.5) + (32 if vivo else 18)
    s = f'<rect x="{direita - w:.1f}" y="{y}" width="{w:.1f}" height="24" rx="12" fill="{t["chip"]}"/>'
    if vivo:
        s += f'<circle class="o" cx="{direita - w + 13:.1f}" cy="{y + 12}" r="3.5" fill="{t["a3"]}"/>'
    return s + texto(round(direita - (w - 14 if vivo else w) / 2, 1), y + 16, rotulo, 11.5, t["suave"], 500, 'text-anchor="middle"')


def projeto(p, ordem):
    def desenhar(t):
        w, h = 420, 216
        defs, fundo = moldura(t, w, h, ordem * .5)
        s = [fundo, texto(24, 36, p["area"], 11, t["a1"], 700, 'letter-spacing=".4"'), selo(t, w - 20, 20, p["selo"]),
             texto(24, 72, p["nome"], 22, t["texto"], 700, 'letter-spacing="-.4"'),
             f'<g transform="translate(378 69)">{simbolo(p["simbolo"], t)}</g>']
        for i, linha in enumerate(quebrar(p["texto"], 14, w - 48)):
            s.append(texto(24, 105 + i * 20, linha, 14, t["suave"]))
        s.append(chips(24, 174, p["stack"], t, w - 48)[0])
        return documento(w, h, f'{p["nome"]}: {p["texto"]}', "".join(s), defs, ESTILO_CARTAO + ESTILO_SIMBOLOS + PARADO)
    return desenhar


def janela(x, y):
    """Tela de login do sistema em desenho. As cores são as do produto, iguais nos dois temas."""
    w, h, azul, escuro, verde, tinta = 400, 236, "#0a66f5", "#083a78", "#49c624", "#0f2d52"
    s = [f'<g transform="translate({x} {y})"><clipPath id="j"><rect width="{w}" height="{h}" rx="14"/></clipPath>'
         f'<clipPath id="e"><rect class="digita" x="246" y="83" width="130" height="18"/></clipPath>'
         f'<g clip-path="url(#j)"><rect width="{w}" height="{h}" fill="#eef4fe"/>'
         '<g class="mapa" fill="none" stroke="#8db9fb">']
    for i in range(11):                              # relevo em curvas de nível
        a = i * 15
        s.append(f'<path opacity="{.75 - i * .04:.2f}" d="M-30 {206 + a * .5:g}C{30 - a * .3:g} {180 + a * .5:g} {50 - a * .2:g} {64 + a:g} {112} {60 + a:g}'
                 f'S{196 + a * .3:g} {170 + a * .5:g} 440 {186 + a * .6:g}"/>')
    for rx, ry in ((46, 15), (32, 10), (18, 5)):
        s.append(f'<ellipse cx="196" cy="34" rx="{rx}" ry="{ry}" opacity=".55"/>')
    s.append("</g>")
    # Marca: o "G" com a prefeitura dentro
    s.append(f'<g class="flutua"><path d="M139 92A42 42 0 1 0 146 134V112H126" fill="none" stroke="{escuro}" stroke-width="15"/>'
             f'<path d="M139 92A42 42 0 0 0 66 108" fill="none" stroke="{azul}" stroke-width="15"/>'
             f'<path d="M107 86V96M107 86H115V91H107" fill="none" stroke="{verde}" stroke-width="2.4"/>'
             f'<path d="M88 108L107 96L126 108zM91 111H123V133H91z" fill="{verde}"/>'
             '<path d="M96 115h4v7h-4zM114 115h4v7h-4zM104 122h6v11h-6z" fill="#fff"/></g>')
    s.append(texto(18, 29, "GovGestão", 15, tinta, 600))
    s.append(texto(18, 222, "Gestão conectada. Cidade mais próxima.", 10.5, tinta, 600))
    # Formulário
    s.append('<rect x="230" y="22" width="152" height="184" rx="12" fill="#fff" stroke="#dbe6f5"/>')
    s.append(texto(242, 48, "Bem-vindo de volta.", 13, tinta, 700))
    for yy, rotulo in ((76, "E-mail institucional"), (122, "Senha")):
        s.append(texto(242, yy, rotulo, 9.5, tinta, 600))
        s.append(f'<rect x="242" y="{yy + 6}" width="128" height="22" rx="6" fill="#fff" stroke="#c3d3e8"/>')
    s.append('<g clip-path="url(#e)">' + texto(250, 97, "nome@municipio.gov.br", 10, "#5a6f8c") + "</g>")
    for i in range(8):
        s.append(f'<circle class="senha" style="animation-delay:{i * .13:.2f}s" cx="{253 + i * 8}" cy="139" r="2.2" fill="{tinta}"/>')
    s.append(f'<rect class="onda" x="242" y="166" width="128" height="26" rx="8" fill="none" stroke="{azul}"/>'
             f'<g class="aperta"><rect x="242" y="166" width="128" height="26" rx="8" fill="{azul}"/>'
             + texto(306, 183, "Acessar ambiente", 11, "#ffffff", 700, 'text-anchor="middle"') + "</g>")
    s.append(f'</g><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="#8db9fb" stroke-opacity=".5"/></g>')
    return "".join(s)


def destaque(celular):
    d = c.DESTAQUE

    def desenhar(t):
        w, h = (420, 500) if celular else (880, 284)
        defs, fundo = moldura(t, w, h)
        x, maximo = (24, 372) if celular else (28, 384)
        s = [fundo, texto(x, 40, d["area"], 11.5, t["a1"], 700, 'letter-spacing=".4"')]
        s.append(selo(t, x + maximo + (4 if celular else 0), 24, d["selo"]))
        s.append(texto(x, 86, d["nome"], 34, t["texto"], 800, 'letter-spacing="-1"'))
        for i, linha in enumerate(quebrar(d["texto"], 14.5, maximo)):
            s.append(texto(x, 116 + i * 21, linha, 14.5, t["suave"]))
        s.append(chips(x, 222 if celular else 230, d["stack"], t, maximo)[0])
        s.append(janela(10, 254) if celular else janela(456, 24))
        return documento(w, h, f'{d["nome"]}: {d["texto"]}', "".join(s), defs, ESTILO_DESTAQUE + PARADO)
    return desenhar


def stack(colunas):
    def desenhar(t):
        w = 880 if colunas == 2 else 420
        col, s, topo = (400 if colunas == 2 else 372), [], 20
        for i in range(0, len(c.STACK), colunas):
            base = topo
            for j, (nome, itens) in enumerate(c.STACK[i:i + colunas]):
                x = (28 if colunas == 2 else 24) + j * (col + 24)
                s.append(texto(x, topo + 18, nome, 14, t["a1"], 700))
                svg, y = chips(x, topo + 32, itens, t, col, 13, 28)
                s.append(svg)
                base = max(base, y)
            topo = base + 24
        fundo = f'<rect x=".5" y=".5" width="{w - 1}" height="{topo - 1}" rx="18" fill="{t["cartao"]}" stroke="{t["linha"]}"/>'
        return documento(w, topo, "Tecnologias", fundo + "".join(s))
    return desenhar


def imagem(nome, alt, celular=False, **atributos):
    """<picture> que troca a imagem conforme o tema e, se houver, a largura da tela."""
    estreita = "(max-width: 767px)"
    claro = "(prefers-color-scheme: light)"
    fontes = []
    if celular:
        fontes += [(f"{claro} and {estreita}", f"light/{nome}-celular"), (estreita, f"dark/{nome}-celular")]
    fontes.append((claro, f"light/{nome}"))
    attrs = "".join(f' {k}="{v}"' for k, v in atributos.items())
    return ("<picture>" + "".join(f'<source media="{m}" srcset="profile/{a}.svg">' for m, a in fontes)
            + f'<img src="profile/dark/{nome}.svg"{attrs} alt="{escape(alt, quote=True)}"></picture>')


def readme():
    d = c.DESTAQUE
    botoes = "\n".join(f'<a href="{l}">{imagem(a, r, height=40)}</a>' for a, r, l, _ in c.BOTOES)
    itens = "\n".join(f"- **{k}:** {v}" for k, v in c.SOBRE_ITENS)
    faz = "\n".join(f"- **{n}:** {t}" for n, t in d["faz"])
    projetos = "\n".join(f'<a href="{p["link"]}">{imagem(p["arquivo"], p["nome"] + ": " + p["texto"], width=400)}</a>'
                         for p in c.PROJETOS)
    sites = " · ".join(f"[{n}]({l})" for n, l in c.SITES)
    tecnologias = "; ".join(f"{n}: {', '.join(i)}" for n, i in c.STACK)
    cabeca = imagem("cabecalho", " ".join(c.NOME) + ". " + c.SLOGAN, True, width="100%")
    grande = imagem("destaque", d["nome"] + ": " + d["texto"], True, width="100%")
    return f"""<!-- Gerado por profile/gen_assets.py. Edite profile/config.py, não este arquivo. -->
<div align="center">

{cabeca}

{botoes}

</div>

## Sobre

{c.SOBRE}

{itens}

## Projetos

<a href="{d["link"]}">{grande}</a>

{d["explica"]}

{faz}

<details>
<summary><b>Ver a tela de login</b></summary>

<br>

<a href="{d["link"]}"><img src="profile/telas/{d["login"]}" width="100%" alt="Tela de login do {d["nome"]}"></a>

</details>

<p align="center">
{projetos}
</p>

**Sites publicados:** {sites}

## Tecnologias

{imagem("stack", tecnologias, True, width="100%")}

## Atividade

{imagem("numeros", "Contribuições, repositórios e linguagens no GitHub", True, width="100%")}

{imagem("contribuicoes-3d", "Contribuições do último ano em 3D: quanto mais alto o bloco, mais contribuições no dia", width="100%")}

<sub>Os desenhos desta página são SVGs gerados em Python, e o GitHub Actions atualiza os números todo dia. <a href="profile">Veja o código</a>.</sub>
"""


if __name__ == "__main__":
    salvar("cabecalho", cabecalho)
    salvar("cabecalho-celular", cabecalho_celular)
    salvar("destaque", destaque(False))
    salvar("destaque-celular", destaque(True))
    salvar("stack", stack(2))
    salvar("stack-celular", stack(1))
    for arquivo, rotulo, _, realce in c.BOTOES:
        salvar(arquivo, botao(rotulo, realce))
    for i, p in enumerate(c.PROJETOS):
        salvar(p["arquivo"], projeto(p, i))
    (PASTA.parent / "README.md").write_text(readme(), encoding="utf-8", newline="\n")
