"""Símbolos animados dos cartões, desenhados em volta do ponto (0, 0), com raio de 20."""

ESTILO_SIMBOLOS = """
.gira{animation:gira 3.6s linear infinite}
@keyframes gira{to{transform:rotate(360deg)}}
.alvo{animation:alvo 3.6s linear infinite}
@keyframes alvo{0%,100%{opacity:.15}12%{opacity:1}}
.vai{animation:vai 2.6s ease-in-out infinite}
@keyframes vai{0%,12%{transform:translateX(-11px);opacity:0}25%{opacity:1}70%{opacity:1}85%,100%{transform:translateX(11px);opacity:0}}
.pulso{stroke-dasharray:34 66;animation:pulso 2.6s linear infinite}
@keyframes pulso{from{stroke-dashoffset:100}}
.sobe{transform-box:fill-box;transform-origin:bottom;animation:sobe 1.9s ease-in-out infinite alternate}
@keyframes sobe{from{transform:scaleY(.35)}}
.bate{transform-box:fill-box;transform-origin:center;animation:bate 1.8s ease-in-out infinite}
@keyframes bate{0%,40%,100%{transform:scale(1)}15%{transform:scale(1.16)}28%{transform:scale(.97)}}
.pisca{animation:pisca 1.1s steps(1) infinite}
@keyframes pisca{50%{opacity:0}}
"""


def radar(t):
    return (f'<g fill="none" stroke="{t["linha"]}" stroke-width="1.5"><circle r="19"/><circle r="12"/><circle r="5"/></g>'
            f'<g class="gira"><path d="M0 0L0 -19A19 19 0 0 1 14.5 -12.3z" fill="{t["a1"]}" opacity=".28"/>'
            f'<path d="M0 0L14.5 -12.3" stroke="{t["a1"]}" stroke-width="2" stroke-linecap="round"/></g>'
            f'<circle class="alvo" style="animation-delay:-2.9s" cx="9" cy="7" r="2.4" fill="{t["a3"]}"/>'
            f'<circle class="alvo" style="animation-delay:-1.3s" cx="-10" cy="-3" r="2.4" fill="{t["a3"]}"/>')


def servicos(t):
    caixa = f'width="13" height="26" rx="4" fill="{t["chip"]}" stroke="{t["a1"]}" stroke-width="1.6"/>'
    return (f'<path d="M-8 0H8" stroke="{t["linha"]}" stroke-width="2"/><rect x="-21" y="-13" {caixa}<rect x="8" y="-13" {caixa}'
            f'<rect class="vai" x="-3" y="-3" width="6" height="6" rx="1.5" fill="{t["a3"]}"/>')


def pulso(t):
    d = "M-21 2H-11L-7 -11L-1 13L5 -5L8 2H21"
    return (f'<path d="{d}" fill="none" stroke="{t["linha"]}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path class="pulso" pathLength="100" d="{d}" fill="none" stroke="{t["a1"]}" stroke-width="2.4" '
            'stroke-linejoin="round" stroke-linecap="round"/>')


def barras(t):
    return f'<path d="M-19 16H19" stroke="{t["linha"]}" stroke-width="2"/>' + "".join(
        f'<rect class="sobe" style="animation-delay:-{i * .6:.1f}s" x="{-17 + i * 9.4:g}" y="{14 - a}" width="6" height="{a}" '
        f'rx="2" fill="{t["a3"] if i == 2 else t["a1"]}"/>' for i, a in enumerate((16, 24, 30, 20)))


def saude(t):
    return (f'<circle r="19" fill="none" stroke="{t["linha"]}" stroke-width="1.5"/>'
            f'<path class="bate" d="M-4 -12H4V-4H12V4H4V12H-4V4H-12V-4H-4z" fill="{t["a1"]}"/>')


def codigo(t):
    return (f'<rect x="-21" y="-16" width="42" height="32" rx="6" fill="{t["chip"]}" stroke="{t["linha"]}" stroke-width="1.5"/>'
            f'<path d="M-9 -6L-15 0L-9 6" fill="none" stroke="{t["a1"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect class="pisca" x="-2" y="-7" width="8" height="14" rx="1.5" fill="{t["a3"]}"/>')


SIMBOLOS = {"radar": radar, "servicos": servicos, "pulso": pulso, "barras": barras, "saude": saude, "codigo": codigo}


def simbolo(nome, t):
    return SIMBOLOS[nome](t)
