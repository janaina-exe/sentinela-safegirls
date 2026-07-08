# coletor.py
# Busca noticias publicas via RSS de busca do Google Noticias. Nao
# precisa de chave de API, e o resultado ja vem ordenado por relevancia
# e data.

import html
import re
import time
import urllib.parse
from datetime import datetime

import feedparser
import requests

from config import PLATAFORMAS, LIMITE_TERMOS_POR_CATEGORIA
from classificador import carregar_criterios, classificar_noticia, identificar_plataforma
from banco import salvar_noticia

CABECALHOS = {"User-Agent": "Mozilla/5.0 (SentinelaDigitalGirls/1.0)"}


def montar_url_busca(termo):
    query = urllib.parse.quote(termo)
    return f"https://news.google.com/rss/search?q={query}&hl=pt-BR&gl=BR&ceid=BR:pt"


def buscar_noticias_por_termo(termo):
    url = montar_url_busca(termo)
    try:
        resposta = requests.get(url, headers=CABECALHOS, timeout=10)
        resposta.raise_for_status()
    except requests.RequestException as erro:
        print(f"  [erro ao buscar '{termo}']: {erro}")
        return []

    feed = feedparser.parse(resposta.content)
    return feed.entries


def montar_termos_de_busca():
    """
    Monta as combinacoes 'termo + plataforma' que vao pra busca.
    Ex: 'grooming Discord', 'aliciamento Roblox'.
    """
    criterios = carregar_criterios()
    termos_busca = []

    for dados in criterios.values():
        for termo in dados["termos"][:LIMITE_TERMOS_POR_CATEGORIA]:
            for plataforma in PLATAFORMAS:
                termos_busca.append(f"{termo} {plataforma}")

    return termos_busca


def limpar_html(texto):
    # o resumo que vem do Google Noticias as vezes traz tags de link junto,
    # entao tiramos isso pra descricao ficar limpa no painel
    sem_tags = re.sub(r"<[^>]+>", "", texto)
    sem_entidades = html.unescape(sem_tags)
    return sem_entidades.strip()


def extrair_fonte(entrada):
    fonte = entrada.get("source")
    if isinstance(fonte, dict):
        return fonte.get("title", "desconhecida")
    return "desconhecida"


def coletar_e_salvar():
    termos_busca = montar_termos_de_busca()
    total_novas = 0

    print(f"Iniciando coleta com {len(termos_busca)} combinacoes de busca...\n")

    for indice, termo_busca in enumerate(termos_busca, start=1):
        print(f"[{indice}/{len(termos_busca)}] buscando: {termo_busca}")
        entradas = buscar_noticias_por_termo(termo_busca)

        for entrada in entradas:
            titulo = entrada.get("title", "")
            link = entrada.get("link", "")
            resumo = entrada.get("summary", "")
            data_publicacao = entrada.get("published", "")

            if not titulo or not link:
                continue

            categorias = classificar_noticia(titulo, resumo)
            if not categorias:
                continue  # so guarda o que realmente bateu com algum criterio

            plataforma_identificada = identificar_plataforma(
                f"{titulo} {resumo}", PLATAFORMAS
            )

            for categoria_info in categorias:
                noticia = {
                    "titulo": titulo,
                    "descricao": limpar_html(resumo),
                    "link": link,
                    "fonte": extrair_fonte(entrada),
                    "data_publicacao": data_publicacao,
                    "plataforma": plataforma_identificada,
                    "categoria": categoria_info["categoria"],
                    "artigo_eca": categoria_info["artigo_eca"],
                    "descricao_eca": categoria_info["descricao_eca"],
                    "recomendacao": categoria_info["recomendacao"],
                    "termos_encontrados": categoria_info["termos_encontrados"],
                    "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
                if salvar_noticia(noticia):
                    total_novas += 1

        time.sleep(1)  # evita martelar o Google Noticias de requisicao

    print(f"\nColeta finalizada. {total_novas} noticias novas salvas no banco.")


if __name__ == "__main__":
    coletar_e_salvar()
