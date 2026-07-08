# classificador.py
# Le o arquivo criterios_eca.csv e usa ele pra classificar as noticias.
# A logica e simples (busca de texto), mas e o suficiente pro escopo do
# projeto e tem a vantagem de ser facil de auditar e explicar.

import csv
from config import CAMINHO_CRITERIOS


def carregar_criterios():
    """
    Le o CSV e agrupa os termos por categoria. Retorna um dicionario:
    {
        "grooming": {
            "termos": ["grooming", "aliciamento", ...],
            "artigo_eca": "Art. 241-D",
            "descricao_eca": "..."
        },
        ...
    }
    """
    criterios = {}

    with open(CAMINHO_CRITERIOS, encoding="utf-8") as arquivo_csv:
        leitor = csv.DictReader(arquivo_csv)
        for linha in leitor:
            categoria = linha["categoria"].strip()
            termo = linha["termo"].strip()

            if categoria not in criterios:
                criterios[categoria] = {
                    "termos": [],
                    "artigo_eca": linha["artigo_eca"].strip(),
                    "descricao_eca": linha["descricao_eca"].strip(),
                    "recomendacao": linha["recomendacao"].strip(),
                }

            criterios[categoria]["termos"].append(termo)

    return criterios


def normalizar(texto):
    return texto.lower().strip()


def classificar_noticia(titulo, resumo=""):
    """
    Recebe titulo e resumo da noticia e devolve uma lista de categorias
    de risco encontradas, cada uma com o artigo do ECA correspondente e
    os termos que bateram no texto.
    """
    criterios = carregar_criterios()
    texto_completo = normalizar(f"{titulo} {resumo}")

    categorias_encontradas = []

    for categoria, dados in criterios.items():
        termos_batidos = [
            termo for termo in dados["termos"] if normalizar(termo) in texto_completo
        ]

        if termos_batidos:
            categorias_encontradas.append(
                {
                    "categoria": categoria,
                    "artigo_eca": dados["artigo_eca"],
                    "descricao_eca": dados["descricao_eca"],
                    "recomendacao": dados["recomendacao"],
                    "termos_encontrados": ", ".join(termos_batidos),
                }
            )

    return categorias_encontradas


def identificar_plataforma(texto, plataformas):
    texto_normalizado = normalizar(texto)
    encontradas = [p for p in plataformas if p.lower() in texto_normalizado]
    return ", ".join(encontradas) if encontradas else "não identificada"
