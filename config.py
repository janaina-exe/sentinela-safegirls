# config.py
# Configurações gerais do projeto. As palavras-chave e os artigos do ECA
# NAO ficam aqui de proposito -- eles estao no arquivo criterios_eca.csv,
# pra quem for atualizar a lista de termos nao precisar mexer em codigo.

PLATAFORMAS = [
    "Discord",
    "TikTok",
    "Instagram",
    "YouTube",
    "Roblox",
    "Kwai",
    "Telegram",
]

CAMINHO_CRITERIOS = "criterios_eca.csv"
BANCO_DADOS = "noticias.db"

# quantos termos de cada categoria realmente entram na busca por
# plataforma, pra nao estourar o limite de requisicoes ao Google Noticias
LIMITE_TERMOS_POR_CATEGORIA = 3
