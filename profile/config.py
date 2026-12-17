"""Conteúdo do perfil. Para mudar um texto, um projeto ou um link, edite só aqui."""

USUARIO = "gabrielgmayrink"
PORTFOLIO = "https://portfolio-gabriel-mayrink.vercel.app"
GITHUB = f"https://github.com/{USUARIO}"

NOME = ("Gabriel", "Mayrink")
MONOGRAMA = "GM"
AREAS = "ENGENHARIA DE SOFTWARE  •  INTEGRAÇÕES  •  DADOS"
SLOGAN = "Construo soluções que conectam tecnologia, dados e negócio."
STATUS = "Disponível para oportunidades"

# Diagrama animado do cabeçalho: entradas -> processamento -> saídas
PIPELINE = {
    "entradas": ["APIs REST", "Arquivos"],
    "centro": "C# / .NET",
    "saidas": ["SQL", "Power BI"],
}

BOTOES = [
    # (arquivo, texto, link, destaque)
    ("btn-portfolio", "Ver portfólio", PORTFOLIO, True),
    ("btn-linkedin", "LinkedIn", "https://www.linkedin.com/in/gabriel-mayrink/", False),
    ("btn-curriculo", "Currículo em PDF", f"{PORTFOLIO}/curriculo-gabriel-mayrink.pdf", False),
]

SOBRE = (
    "Estudante de **Engenharia de Software** em Timóteo, Minas Gerais. Gosto de entender o "
    "problema antes de escolher a tecnologia, e o que mais faço é ligar sistemas: consumir "
    "APIs, validar e guardar os dados, e transformar isso em telas e indicadores que alguém "
    "usa para decidir. Hoje desenvolvo o **GovGestão**, plataforma de gestão municipal."
)
SOBRE_ITENS = [
    ("Experiência", "Estágio de TI na CAB Tecnologia e Serviços (ago 2025 a ago 2026): "
                    "integrações em C#, SQL Server e Power BI"),
    ("Formação", "Engenharia de Software, Centro Universitário Católica do Leste de Minas (2024 a 2027)"),
    ("Estudando", "Carreira Backend Java, na Alura"),
    ("Procuro", "Desafios em backend, integrações e dados"),
]

# Projeto principal, em cartão largo, com a tela de login desenhada e animada.
DESTAQUE = {
    "area": "GESTÃO PÚBLICA",
    "nome": "GovGestão",
    "selo": "Em desenvolvimento",
    "texto": "Plataforma da GovPreços que reúne o trabalho da assistência social, da educação "
             "e da saúde do município em um só acesso. Sou o responsável pelo desenvolvimento.",
    "stack": ["Next.js", "React", "TypeScript", "PostgreSQL"],
    "link": f"{PORTFOLIO}/projetos/govgestao",
    "explica": "O município contrata só os módulos de que precisa, e cada pessoa vê apenas o que o seu perfil permite.",
    "faz": [
        ("GovSocial, pronto para uso", "organiza atendimentos, famílias, serviços e benefícios da assistência social "
         "e calcula o relatório mensal (RMA) a partir dos registros."),
        ("GovEdu, em desenvolvimento", "matrículas, turmas e frequência."),
        ("GovSaúde, em desenvolvimento", "agendas e agendamentos."),
    ],
    "login": "login.webp",    # em profile/telas
}

# Selos que aparecem com a luz piscando.
SELOS_VIVOS = {"No ar", "Em desenvolvimento"}

# "simbolo" é o desenho animado do cartão. As opções estão em simbolos.py.
PROJETOS = [
    {
        "arquivo": "projeto-nexo",
        "simbolo": "radar",
        "area": "LICITAÇÕES • DADOS PÚBLICOS",
        "nome": "Nexo Radar",
        "selo": "No ar",
        "texto": "Coleta as licitações abertas no PNCP e mostra a cada empresa, com login "
                 "próprio, as que combinam com o perfil dela.",
        "stack": ["Python", "React", "TypeScript", "Supabase"],
        "link": f"{GITHUB}/nexo-radar",
    },
    {
        "arquivo": "projeto-notas",
        "simbolo": "servicos",
        "area": "MICROSSERVIÇOS • FATURAMENTO",
        "nome": "Emissão de Notas Fiscais",
        "selo": "Teste técnico",
        "texto": "Estoque e faturamento em serviços separados. A baixa é idempotente e "
                 "atômica, então o saldo não fica negativo.",
        "stack": ["ASP.NET Core 8", "Angular", "PostgreSQL"],
        "link": f"{GITHUB}/Korp_Teste_GabrielMayrink",
    },
    {
        "arquivo": "projeto-telemetria",
        "simbolo": "pulso",
        "area": "INTEGRAÇÕES • OBSERVABILIDADE",
        "nome": "TelemetriaCAB",
        "selo": "Estudo de caso",
        "texto": "Serviço que audita integrações de dados por execução e por item, e "
                 "reprocessa as falhas em segundo plano.",
        "stack": [".NET 8", "C#", "SQL Server"],
        "link": f"{PORTFOLIO}/projetos/telemetria-cab",
    },
    {
        "arquivo": "projeto-auditagov",
        "simbolo": "barras",
        "area": "DADOS PÚBLICOS • AUDITORIA",
        "nome": "AuditaGov",
        "selo": "Estudo de caso",
        "texto": "Painel que cruza contratos, empenhos e liquidações, aponta inconsistências "
                 "e exporta a análise para o Excel.",
        "stack": ["Python", "Streamlit", "Pandas"],
        "link": f"{PORTFOLIO}/projetos/auditagov",
    },
    {
        "arquivo": "projeto-saude",
        "simbolo": "saude",
        "area": "SAÚDE • API",
        "nome": "SaúdeControl",
        "selo": "Estudo de caso",
        "texto": "API de gestão clínica com pacientes, agendamentos, perfis de acesso e "
                 "registro de auditoria.",
        "stack": ["ASP.NET Core", "EF Core", "PostgreSQL"],
        "link": f"{PORTFOLIO}/projetos/saude-control",
    },
    {
        "arquivo": "projeto-portfolio",
        "simbolo": "codigo",
        "area": "FRONTEND • SEO",
        "nome": "Portfólio e LunAI",
        "selo": "No ar",
        "texto": "Meu site, com estudos de caso e a LunAI, uma assistente que responde "
                 "direto no navegador, sem API externa.",
        "stack": ["Next.js", "React", "TypeScript"],
        "link": f"{GITHUB}/portfolio-gabriel-mayrink",
    },
]

SITES = [
    ("Mayrink Odontologia", f"{PORTFOLIO}/projetos/mayrink-odontologia"),
    ("Yana & Erisson Odontologia", f"{PORTFOLIO}/projetos/yana-erisson-odontologia"),
    ("Public Assessoria em Gestão", "https://site-public-six.vercel.app"),
]

STACK = [
    ("Backend e integrações", ["C#", ".NET 8", "ASP.NET Core", "EF Core", "APIs REST", "Python"]),
    ("Frontend", ["React", "Next.js", "Angular", "TypeScript", "Tailwind CSS"]),
    ("Dados", ["SQL Server", "PostgreSQL", "Power BI", "DAX", "Pandas", "Excel"]),
    ("Engenharia", ["Clean Architecture", "Git", "GitHub Actions", "Swagger", "xUnit"]),
]

# Fora do gráfico de linguagens: marcação, estilo e scripts de apoio.
LINGUAGENS_IGNORADAS = {"HTML", "CSS", "SCSS", "PowerShell", "Shell", "Batchfile", "Dockerfile"}
# Repositórios próprios que não devem entrar na soma de linguagens.
REPOS_IGNORADOS = {USUARIO}
