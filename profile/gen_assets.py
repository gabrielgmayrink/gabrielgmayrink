"""Gera o visual fixo (cabeçalho, botões, títulos, projetos, stack) e o README.md."""
from html import escape

import config as c
from svg import PASTA, chips, degrade, documento, largura, quebrar, salvar, texto

ANIMACAO = """
.p{stroke-dasharray:10 190;animation:p 3.2s linear infinite}
.p2{animation-delay:-1.1s}.p3{animation-delay:-2s}.p4{animation-delay:-.5s}
.o{animation:o 2.4s ease-in-out infinite}
@keyframes p{from{stroke-dashoffset:200}to{stroke-dashoffset:0}}
@keyframes o{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){.p,.o{animation:none}.p{stroke-dasharray:none;opacity:.5}}
"""


def cabecalho(t):
    w, h = 880, 320
    defs = (
        degrade(t)
        + f'<radialGradient id="b1" cx=".82" cy=".1" r=".6"><stop stop-color="{t["a2"]}" '
          f'stop-opacity="{t["brilho"]}"/><stop offset="1" stop-color="{t["a2"]}" stop-opacity="0"/></radialGradient>'
        + f'<radialGradient id="b2" cx=".05" cy=".9" r=".5"><stop stop-color="{t["a1"]}" '
          f'stop-opacity="{t["brilho"] * .7:.2f}"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>'
        + f'<pattern id="gr" width="40" height="40" patternUnits="userSpaceOnUse">'
          f'<path d="M40 0H0V40" fill="none" stroke="{t["linha"]}" stroke-opacity=".45"/></pattern>'
        + f'<clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath>'
    )
    s = [f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{t["fundo"]}"/>'
         f'<rect width="{w}" height="{h}" fill="url(#gr)"/><rect width="{w}" height="{h}" fill="url(#b1)"/>'
         f'<rect width="{w}" height="{h}" fill="url(#b2)"/></g>'
         f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="{t["linha"]}"/>']

    # Monograma, áreas, nome e slogan
    s.append(f'<rect x="36" y="32" width="40" height="40" rx="11" fill="{t["a1"]}"/>')
    s.append(texto(56, 58, c.MONOGRAMA, 16, t["sobre_a"], 800, 'text-anchor="middle"'))
    s.append(texto(90, 57, c.AREAS, 12, t["a1"], 700, 'xml:space="preserve"'))
    for i, parte in enumerate(c.NOME):
        cor = "url(#g)" if i else t["texto"]
        s.append(texto(33, 144 + i * 66, parte, 68, cor, 800, 'letter-spacing="-2.5"'))
    for i, linha in enumerate(quebrar(c.SLOGAN, 17, 350)):
        s.append(texto(36, 252 + i * 25, linha, 17, t["suave"]))

    # Situação, no canto
    lw = largura(c.STATUS, 12.5) + 40
    s.append(f'<rect x="{844 - lw:.1f}" y="36" width="{lw:.1f}" height="32" rx="16" fill="{t["cartao"]}" stroke="{t["linha"]}"/>'
             f'<circle class="o" cx="{844 - lw + 17:.1f}" cy="52" r="4" fill="{t["a3"]}"/>')
    s.append(texto(round(844 - lw + 28, 1), 56.5, c.STATUS, 12.5, t["suave"]))

    # Pipeline: linhas primeiro, caixas por cima
    nw, nh, xs, ya, yb, ym = 104, 46, (430, 585, 740), 118, 232, 175
    curvas = []
    for y in (ya, yb):
        curvas.append(f"M{xs[0] + nw} {y}C{xs[0] + nw + 30} {y} {xs[1] - 30} {ym} {xs[1]} {ym}")
        curvas.append(f"M{xs[1] + nw} {ym}C{xs[1] + nw + 30} {ym} {xs[2] - 30} {y} {xs[2]} {y}")
    for i, d in enumerate(curvas):
        s.append(f'<path d="{d}" fill="none" stroke="{t["linha"]}" stroke-width="2"/>'
                 f'<path class="p p{i + 1}" d="{d}" fill="none" stroke="{t["a1"]}" stroke-width="3" stroke-linecap="round"/>')
    caixas = [(xs[0], y, n, False) for y, n in zip((ya, yb), c.PIPELINE["entradas"])]
    caixas += [(xs[1], ym, c.PIPELINE["centro"], True)]
    caixas += [(xs[2], y, n, False) for y, n in zip((ya, yb), c.PIPELINE["saidas"])]
    for x, y, nome, central in caixas:
        borda = "url(#g)" if central else t["linha"]
        s.append(f'<rect x="{x}" y="{y - nh / 2:g}" width="{nw}" height="{nh}" rx="13" fill="{t["cartao"]}" '
                 f'stroke="{borda}" stroke-width="{2 if central else 1.2}"/>')
        s.append(texto(x + nw / 2, y + 5, nome, 14, t["texto"], 700 if central else 500, 'text-anchor="middle"'))
    return documento(w, h, " ".join(c.NOME) + ": " + c.SLOGAN, "".join(s), defs, ANIMACAO)


def botao(rotulo, destaque):
    def desenhar(t):
        w = round(largura(rotulo, 14, True) + 40)
        fundo, cor, borda = (t["a1"], t["sobre_a"], t["a1"]) if destaque else (t["cartao"], t["texto"], t["linha"])
        return documento(w, 40, rotulo,
                         f'<rect x=".5" y=".5" width="{w - 1}" height="39" rx="12" fill="{fundo}" stroke="{borda}"/>'
                         + texto(w / 2, 25, rotulo, 14, cor, 600, 'text-anchor="middle"'))
    return desenhar


def projeto(p):
    def desenhar(t):
        w, h = 420, 216
        s = [f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t["cartao"]}" stroke="{t["linha"]}"/>',
             texto(24, 36, p["area"], 11, t["a1"], 700, 'letter-spacing=".4"')]
        sw = largura(p["selo"], 11.5) + 18
        s.append(f'<rect x="{w - 20 - sw:.1f}" y="20" width="{sw:.1f}" height="24" rx="12" fill="{t["chip"]}"/>')
        s.append(texto(round(w - 20 - sw / 2, 1), 36, p["selo"], 11.5, t["suave"], 500, 'text-anchor="middle"'))
        s.append(texto(24, 72, p["nome"], 22, t["texto"], 700, 'letter-spacing="-.4"'))
        for i, linha in enumerate(quebrar(p["texto"], 14, w - 48)):
            s.append(texto(24, 99 + i * 20, linha, 14, t["suave"]))
        s.append(chips(24, 170, p["stack"], t, w - 48)[0])
        return documento(w, h, f'{p["nome"]}: {p["texto"]}', "".join(s))
    return desenhar


def stack(t):
    col, s, fim = 400, [], 0
    topo = 20
    for i in range(0, len(c.STACK), 2):
        base = topo
        for j, (nome, itens) in enumerate(c.STACK[i:i + 2]):
            x = 28 + j * (col + 24)
            s.append(texto(x, topo + 18, nome, 14, t["a1"], 700))
            svg, y = chips(x, topo + 32, itens, t, col, 13, 28)
            s.append(svg)
            base = max(base, y)
        topo = fim = base + 24
    moldura = f'<rect x=".5" y=".5" width="879" height="{fim - 1}" rx="18" fill="{t["cartao"]}" stroke="{t["linha"]}"/>'
    return documento(880, fim, "Tecnologias", moldura + "".join(s))


def imagem(nome, alt, **atributos):
    """<picture> que troca a imagem conforme o tema claro ou escuro do GitHub."""
    attrs = "".join(f' {k}="{v}"' for k, v in atributos.items())
    return (f'<picture><source media="(prefers-color-scheme: light)" srcset="profile/light/{nome}.svg">'
            f'<img src="profile/dark/{nome}.svg"{attrs} alt="{escape(alt, quote=True)}"></picture>')


def readme():
    botoes = "\n".join(f'<a href="{l}">{imagem(a, r, height=40)}</a>' for a, r, l, _ in c.BOTOES)
    itens = "\n".join(f"- **{k}:** {v}" for k, v in c.SOBRE_ITENS)
    projetos = "\n".join(f'<a href="{p["link"]}">{imagem(p["arquivo"], p["nome"] + ": " + p["texto"], width=400)}</a>'
                         for p in c.PROJETOS)
    sites = " · ".join(f"[{n}]({l})" for n, l in c.SITES)
    tecnologias = "; ".join(f"{n}: {', '.join(i)}" for n, i in c.STACK)
    return f"""<!-- Gerado por profile/gen_assets.py. Edite profile/config.py, não este arquivo. -->
<div align="center">

{imagem("cabecalho", " ".join(c.NOME) + ". " + c.SLOGAN, width="100%")}

{botoes}

</div>

## Sobre

{c.SOBRE}

{itens}

## Projetos

<p align="center">
{projetos}
</p>

**Sites publicados:** {sites}

## Tecnologias

{imagem("stack", tecnologias, width="100%")}

## Atividade

{imagem("numeros", "Contribuições, repositórios e linguagens no GitHub", width="100%")}

{imagem("contribuicoes-3d", "Contribuições do último ano em 3D: quanto mais alto o bloco, mais contribuições no dia", width="100%")}

<sub>Os desenhos desta página são SVGs gerados em Python, e o GitHub Actions atualiza os números todo dia. <a href="profile">Veja o código</a>.</sub>
"""


if __name__ == "__main__":
    salvar("cabecalho", cabecalho)
    salvar("stack", stack)
    for arquivo, rotulo, _, destaque in c.BOTOES:
        salvar(arquivo, botao(rotulo, destaque))
    for p in c.PROJETOS:
        salvar(p["arquivo"], projeto(p))
    (PASTA.parent / "README.md").write_text(readme(), encoding="utf-8", newline="\n")
