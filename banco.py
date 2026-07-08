# banco.py
# Cuida da parte de persistencia: criar a tabela, salvar noticia nova
# (evitando duplicata) e buscar tudo que ja foi salvo.

import sqlite3
from config import BANCO_DADOS


def conectar():
    return sqlite3.connect(BANCO_DADOS)


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS noticias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            link TEXT UNIQUE NOT NULL,
            fonte TEXT,
            data_publicacao TEXT,
            plataforma TEXT,
            categoria TEXT,
            artigo_eca TEXT,
            descricao_eca TEXT,
            recomendacao TEXT,
            termos_encontrados TEXT,
            data_coleta TEXT
        )
        """
    )
    conexao.commit()
    conexao.close()


def ja_existe(link):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT 1 FROM noticias WHERE link = ?", (link,))
    existe = cursor.fetchone() is not None
    conexao.close()
    return existe


def salvar_noticia(noticia):
    if ja_existe(noticia["link"]):
        return False

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
        INSERT INTO noticias (
            titulo, descricao, link, fonte, data_publicacao, plataforma,
            categoria, artigo_eca, descricao_eca, recomendacao, termos_encontrados, data_coleta
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            noticia["titulo"],
            noticia["descricao"],
            noticia["link"],
            noticia["fonte"],
            noticia["data_publicacao"],
            noticia["plataforma"],
            noticia["categoria"],
            noticia["artigo_eca"],
            noticia["descricao_eca"],
            noticia["recomendacao"],
            noticia["termos_encontrados"],
            noticia["data_coleta"],
        ),
    )
    conexao.commit()
    conexao.close()
    return True


def buscar_todas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM noticias ORDER BY data_coleta DESC")
    colunas = [c[0] for c in cursor.description]
    linhas = cursor.fetchall()
    conexao.close()
    return colunas, linhas


def contar_noticias():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT COUNT(*) FROM noticias")
    total = cursor.fetchone()[0]
    conexao.close()
    return total
