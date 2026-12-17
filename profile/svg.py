"""Peças comuns dos SVGs: temas, medidas de texto e molduras."""
from html import escape
from pathlib import Path

PASTA = Path(__file__).resolve().parent
FONTE = "Inter,'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"

# Mesmas cores do portfólio (tema escuro e tema claro).
TEMAS = {
    "dark": {
        "fundo": "#0c0e14", "cartao": "#11141d", "chip": "#1b202d", "linha": "#262b38",
        "texto": "#f5f7fb", "suave": "#a7adbb", "fraco": "#8b93a5",
        "a1": "#75e8ff", "a2": "#7776ff", "a3": "#b5ffda", "sobre_a": "#071016",
        "brilho": 0.20,
        # 3D: dia vazio e depois quatro degraus de um único tom
        "escala": ["#242b3a", "#1f5a6b", "#2f8ba0", "#4fbdd4", "#8beeff"],
    },
    "light": {
        "fundo": "#f7f9fc", "cartao": "#ffffff", "chip": "#edf1f6", "linha": "#d5dbe5",
        "texto": "#111521", "suave": "#4a5262", "fraco": "#626b7c",
        "a1": "#007f9b", "a2": "#5554d7", "a3": "#147a55", "sobre_a": "#ffffff",
        "brilho": 0.10,
        "escala": ["#e6ebf2", "#a5d8e4", "#5fb4c8", "#1f8ca6", "#00596e"],
    },
}

ESTREITAS = set("iljtfrI.,:;'|!()[] /")
LARGAS = set("mwMW@%&")


def largura(texto, tamanho, negrito=False):
    """Largura aproximada em px. Estima para mais, porque a fonte varia por sistema."""
    soma = 0.0
    for c in texto:
        if c in ESTREITAS:
            soma += 0.32
        elif c in LARGAS:
            soma += 0.90
        elif c.isupper() or c in "#+":
            soma += 0.69
        else:
            soma += 0.56
    return soma * tamanho * (1.06 if negrito else 1.0)


def quebrar(texto, tamanho, maximo):
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = f"{atual} {palavra}".strip()
        if atual and largura(teste, tamanho) > maximo:
            linhas.append(atual)
            atual = palavra
        else:
            atual = teste
    return linhas + [atual]


def texto(x, y, conteudo, tam, cor, peso=400, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{tam:g}" font-weight="{peso}" '
            f'fill="{cor}" {extra}>{escape(conteudo)}</text>')


def chips(x, y, itens, t, maximo, tam=12.5, alt=26):
    """Desenha etiquetas em linha, quebrando quando não cabem. Devolve (svg, y final)."""
    partes, cx = [], x
    for item in itens:
        w = largura(item, tam, True) + 20
        if cx > x and cx + w > x + maximo:
            cx, y = x, y + alt + 8
        partes.append(f'<rect x="{cx:.1f}" y="{y:g}" width="{w:.1f}" height="{alt}" rx="8" '
                      f'fill="{t["chip"]}" stroke="{t["linha"]}"/>')
        partes.append(texto(round(cx + w / 2, 1), y + alt / 2 + tam * 0.35, item, tam,
                            t["texto"], 500, 'text-anchor="middle"'))
        cx += w + 8
    return "".join(partes), y + alt


# Quem pediu menos movimento no sistema vê tudo parado e completo.
PARADO = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

ESTILO_DEGRADE = """
.s1{animation:s1 9s ease-in-out infinite alternate}.s2{animation:s2 9s ease-in-out infinite alternate}.s3{animation:s3 9s ease-in-out infinite alternate}
@keyframes s1{to{stop-color:%(a2)s}}@keyframes s2{to{stop-color:%(a3)s}}@keyframes s3{to{stop-color:%(a1)s}}
"""


def degrade(t, ident="g", vivo=False):
    if vivo:
        paradas = "".join(f'<stop class="s{i}" offset="{o}" stop-color="{t[k]}"/>'
                          for i, o, k in ((1, 0, "a1"), (2, .55, "a2"), (3, 1, "a3")))
        return (f'<style>{ESTILO_DEGRADE % t}</style><linearGradient id="{ident}" x1="0" y1="0" x2="1" y2="0">'
                f'{paradas}</linearGradient>')
    return (f'<linearGradient id="{ident}" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{t["a1"]}"/><stop offset=".55" stop-color="{t["a2"]}"/>'
            f'<stop offset="1" stop-color="{t["a3"]}"/></linearGradient>')


def documento(w, h, titulo, corpo, defs="", estilo=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" font-family="{FONTE}">'
            f'<title>{escape(titulo)}</title><defs>{defs}</defs>'
            f'<style>{estilo}</style>{corpo}</svg>\n')


def salvar(nome, desenhar):
    """Gera a versão escura e a clara do mesmo desenho."""
    for tema, t in TEMAS.items():
        destino = PASTA / tema / f"{nome}.svg"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(desenhar(t), encoding="utf-8", newline="\n")
