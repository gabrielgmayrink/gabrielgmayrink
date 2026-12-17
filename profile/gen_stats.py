"""Busca os dados na API do GitHub e desenha os números e o gráfico 3D.

Uso: GH_TOKEN=... python profile/gen_stats.py
     python profile/gen_stats.py --dados arquivo.json   (sem rede, para testar)
"""
import json
import math
import os
import sys
import urllib.request
from datetime import date

import config as c
from svg import PARADO, documento, salvar, texto

CONSULTA = """
query($login:String!, $cursor:String) {
  user(login:$login) {
    contributionsCollection { contributionCalendar {
      totalContributions
      weeks { contributionDays { date contributionCount } } } }
    repositories(first:100, after:$cursor, ownerAffiliations:OWNER, isFork:false) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { name languages(first:20) { edges { size node { name } } } } }
  }
}"""
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def consultar(token, cursor=None):
    corpo = json.dumps({"query": CONSULTA, "variables": {"login": c.USUARIO, "cursor": cursor}})
    pedido = urllib.request.Request(
        "https://api.github.com/graphql", corpo.encode(),
        {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "perfil-github"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        dados = json.load(resposta)
    if dados.get("errors") or not (dados.get("data") or {}).get("user"):
        sys.exit(f"A API do GitHub recusou a consulta: {dados.get('errors')}")
    return dados["data"]["user"]


def buscar(token):
    usuario = consultar(token)
    calendario = usuario["contributionsCollection"]["contributionCalendar"]
    dias = [(d["date"], d["contributionCount"]) for s in calendario["weeks"] for d in s["contributionDays"]]
    repos, linguagens = usuario["repositories"], {}
    total_repos = repos["totalCount"]
    while True:
        for repo in repos["nodes"]:
            if repo["name"] in c.REPOS_IGNORADOS:
                total_repos -= 1
                continue
            for e in repo["languages"]["edges"]:
                nome = e["node"]["name"]
                linguagens[nome] = linguagens.get(nome, 0) + e["size"]
        if not repos["pageInfo"]["hasNextPage"]:
            break
        repos = consultar(token, repos["pageInfo"]["endCursor"])["repositories"]
    return {"total": calendario["totalContributions"], "dias": dias,
            "repositorios": total_repos, "linguagens": linguagens}


def numero(n):
    return f"{n:,}".replace(",", ".")


def dia_curto(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month - 1]}"


ESTILO_NUMEROS = """
.cresce{transform-box:fill-box;transform-origin:left;animation:cresce 1.1s cubic-bezier(.16,1,.3,1) both}
@keyframes cresce{from{transform:scaleX(0)}}
"""

# Os blocos nascem do chão e depois uma onda percorre o ano inteiro.
ESTILO_3D = """
.f{animation:onda 8s ease-in-out infinite}
@keyframes onda{0%,13%,100%{transform:none}6%{transform:translateY(-7px)}}
.n{transform-box:fill-box;transform-origin:bottom;animation:nasce 1s cubic-bezier(.2,1.3,.4,1) both}
@keyframes nasce{from{transform:scaleY(0)}}
.r{animation:rotulo .6s 2.2s both}
@keyframes rotulo{from{opacity:0}}
"""


def numeros(dados, celular=False):
    linguas = {k: v for k, v in dados["linguagens"].items() if k not in c.LINGUAGENS_IGNORADAS}
    soma = sum(linguas.values()) or 1
    topo = sorted(linguas.items(), key=lambda i: -i[1])[:5]
    blocos = [(numero(dados["total"]), "contribuições no último ano"),
              (numero(dados["repositorios"]), "repositórios próprios"),
              (numero(len(linguas)), "linguagens usadas")]
    curtos = ["contribuições", "repositórios", "linguagens"]

    def desenhar(t):
        s = []
        if celular:                                # três números em linha e as linguagens embaixo
            w, h, gx, gy, gw, rot, comp = 420, 344, 0, 106, 420, 116, 190
            for i, (valor, _) in enumerate(blocos):
                x = i * 143
                s.append(f'<rect x="{x + .5}" y=".5" width="133" height="93" rx="16" fill="{t["cartao"]}" stroke="{t["linha"]}"/>')
                s.append(texto(x + 67, 46, valor, 30, t["texto"], 700, 'text-anchor="middle"'))
                s.append(texto(x + 67, 72, curtos[i], 13, t["suave"], 400, 'text-anchor="middle"'))
        else:
            w, h, gx, gy, gw, rot, comp = 880, 232, 288, 0, 592, 118, 340
            for i, (valor, rotulo) in enumerate(blocos):
                y = i * 80
                s.append(f'<rect x=".5" y="{y + .5}" width="271" height="71" rx="16" fill="{t["cartao"]}" stroke="{t["linha"]}"/>')
                s.append(texto(22, y + 46, valor, 30, t["texto"], 700))
                s.append(texto(250, y + 43, rotulo, 13, t["suave"], 400, 'text-anchor="end"'))
        s.append(f'<rect x="{gx + .5}" y="{gy + .5}" width="{gw - 1}" height="{h - gy - 1}" rx="16" fill="{t["cartao"]}" stroke="{t["linha"]}"/>')
        s.append(texto(gx + 24, gy + 34, "Linguagens, por volume de código", 14, t["texto"], 600))
        maior = topo[0][1] if topo else 1
        for i, (nome, tamanho) in enumerate(topo):
            y, x = gy + 64 + i * 33, gx + 24 + rot
            barra = max(6, comp * tamanho / maior)
            s.append(texto(gx + 24, y + 5, nome, 13.5, t["suave"]))
            s.append(f'<path class="cresce" style="animation-delay:{.2 + i * .12:.2f}s" d="M{x} {y - 6}h{barra - 4:.1f}a4 4 0 0 1 4 4v4a4 4 0 0 1 -4 4h-{barra - 4:.1f}z" fill="{t["a1"]}"/>')
            pct = f"{100 * tamanho / soma:.1f}".replace(".", ",") + "%"
            s.append(texto(round(x + barra + 10, 1), y + 5, pct, 13, t["texto"], 600))
        return documento(w, h, "Números do GitHub", "".join(s), estilo=ESTILO_NUMEROS + PARADO)
    return desenhar


def contribuicoes_3d(dados):
    dias = dados["dias"]
    maximo = max((n for _, n in dias), default=0) or 1
    primeiro = date.fromisoformat(dias[0][0])
    recuo = (primeiro.weekday() + 1) % 7          # o calendário começa no domingo
    celulas = [((i + recuo) // 7, (i + recuo) % 7, iso, n) for i, (iso, n) in enumerate(dias)]
    ativos = sum(1 for _, n in dias if n)

    # Projeção: cada semana anda para a direita e para baixo, cada dia para a esquerda.
    sx, sy, dx, dy, x0, y0, altura = 14.3, 2.9, -7.2, 5.4, 84, 146, 86

    def ponto(semana, dia, z=0.0):
        return x0 + semana * sx + dia * dx, y0 + semana * sy + dia * dy - z

    def face(pontos, cor, sombra=0.0):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pontos) + "z"
        preto = f'<path d="{d}" fill="#000" fill-opacity="{sombra}"/>' if sombra else ""
        return f'<path d="{d}" fill="{cor}"/>' + preto

    def desenhar(t):
        s = ['<rect x=".5" y=".5" width="879" height="387" rx="18" '
             f'fill="{t["cartao"]}" stroke="{t["linha"]}"/>',
             texto(28, 42, f'{numero(dados["total"])} contribuições no último ano', 18, t["texto"], 700),
             texto(28, 65, f"em {ativos} dias ativos", 13.5, t["suave"])]
        pico, f = None, 0.07                      # f: folga entre os blocos
        for semana, dia, iso, n in celulas:
            nivel = 0 if not n else min(4, 1 + int(3.999 * math.sqrt(n / maximo)))
            z = 2 if not n else 8 + (altura - 8) * math.sqrt(n / maximo)
            cor = t["escala"][nivel]
            a, b, e, g = semana + f, semana + 1 - f, dia + f, dia + 1 - f
            topo = face([ponto(a, e, z), ponto(b, e, z), ponto(b, g, z), ponto(a, g, z)], cor)
            onda = f'class="f" style="animation-delay:{2.5 + (semana + dia * .6) * .055:.2f}s"'
            if n:
                lados = (face([ponto(a, g, z), ponto(b, g, z), ponto(b, g), ponto(a, g)], cor, .22)
                         + face([ponto(b, e, z), ponto(b, g, z), ponto(b, g), ponto(b, e)], cor, .42))
                s.append(f'<g {onda}><g class="n" style="animation-delay:{.2 + semana * .03:.2f}s">{lados}{topo}</g></g>')
            else:
                s.append(topo.replace("<path", f"<path {onda}", 1))
            if n == maximo and pico is None:
                pico = (*ponto(semana + .5, dia + .5, z), iso, n)
        if pico:
            x, y, iso, n = pico
            lado = "end" if x > 700 else "start"
            desvio = -10 if lado == "end" else 10
            s.append(f'<g class="r"><path d="M{x:.1f} {y - 4:.1f}V{y - 24:.1f}" stroke="{t["suave"]}"/>')
            s.append(texto(round(x + desvio, 1), round(y - 18, 1), f"{n} em {dia_curto(iso)}", 13, t["texto"], 600,
                           f'text-anchor="{lado}"') + "</g>")
        # Meses na borda da frente, pulando os que ficariam colados
        anterior = -9
        for semana, dia, iso, _ in celulas:
            d = date.fromisoformat(iso)
            if d.day == 1 and semana - anterior >= 3 and semana < 52:
                x, y = ponto(semana, 7)
                s.append(texto(round(x, 1), round(y + 18, 1), MESES[d.month - 1], 12, t["fraco"], 400, 'text-anchor="middle"'))
                anterior = semana
        # Legenda
        s.append(texto(28, 360, "menos", 12, t["fraco"]))
        for i, cor in enumerate(t["escala"]):
            s.append(f'<rect x="{72 + i * 17}" y="349" width="14" height="14" rx="3" fill="{cor}"/>')
        s.append(texto(163, 360, "mais", 12, t["fraco"]))
        return documento(880, 388, f'{dados["total"]} contribuições no último ano', "".join(s), estilo=ESTILO_3D + PARADO)
    return desenhar


if __name__ == "__main__":
    if "--dados" in sys.argv:
        with open(sys.argv[sys.argv.index("--dados") + 1], encoding="utf-8") as arq:
            dados = json.load(arq)
    else:
        token = os.environ.get("GH_TOKEN") or sys.exit("Defina GH_TOKEN.")
        dados = buscar(token)
    salvar("numeros", numeros(dados))
    salvar("numeros-celular", numeros(dados, celular=True))
    salvar("contribuicoes-3d", contribuicoes_3d(dados))
    print(f'{dados["total"]} contribuições, {dados["repositorios"]} repositórios')
