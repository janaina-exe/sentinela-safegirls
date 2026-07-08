# painel.py
# Dashboard de acompanhamento das noticias coletadas e classificadas.
# Roda com: streamlit run painel.py

import pandas as pd
import streamlit as st

from banco import buscar_todas, criar_tabela
from coletor import coletar_e_salvar

st.set_page_config(page_title="Sentinela SafeGirls", page_icon="🛡️", layout="wide")

criar_tabela()  # garante que a tabela existe mesmo rodando o painel direto

st.title("🛡️ Sentinela SafeGirls")
st.caption(
    "Painel de acompanhamento de noticias publicas sobre riscos a "
    "seguranca digital de meninas em plataformas online, com base no ECA."
)

# ---------- botao de atualizacao manual ----------
# util principalmente depois do deploy, quando o banco comeca vazio
# e alguem precisa disparar a primeira coleta direto pelo navegador
col_titulo, col_botao = st.columns([4, 1])
with col_botao:
    if st.button("🔄 Atualizar notícias"):
        with st.spinner("Buscando notícias novas... isso pode levar alguns minutos"):
            coletar_e_salvar()
        st.success("Coleta finalizada!")
        st.rerun()

colunas, linhas = buscar_todas()

if not linhas:
    st.warning(
        "Ainda nao ha noticias no banco de dados. Rode 'python main.py' "
        "primeiro para coletar as noticias."
    )
    st.stop()

df = pd.DataFrame(linhas, columns=colunas)
df["data_coleta"] = pd.to_datetime(df["data_coleta"], errors="coerce")

# ---------- filtros ----------
st.sidebar.header("Filtros")

categorias_disponiveis = sorted(df["categoria"].dropna().unique().tolist())
categorias_selecionadas = st.sidebar.multiselect(
    "Categoria de risco", categorias_disponiveis, default=categorias_disponiveis
)

plataformas_disponiveis = sorted(df["plataforma"].dropna().unique().tolist())
plataformas_selecionadas = st.sidebar.multiselect(
    "Plataforma", plataformas_disponiveis, default=plataformas_disponiveis
)

df_filtrado = df[
    df["categoria"].isin(categorias_selecionadas)
    & df["plataforma"].isin(plataformas_selecionadas)
]

# ---------- metricas ----------
col1, col2, col3 = st.columns(3)
col1.metric("Total de noticias", len(df_filtrado))
col2.metric("Categorias de risco", df_filtrado["categoria"].nunique())
col3.metric("Plataformas identificadas", df_filtrado["plataforma"].nunique())

# ---------- download em csv ----------
csv_para_download = df_filtrado.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Baixar dados filtrados em CSV",
    data=csv_para_download,
    file_name="noticias_sentinela.csv",
    mime="text/csv",
)

st.divider()

# ---------- lista detalhada ----------
st.subheader("Noticias coletadas")

for _, linha in df_filtrado.iterrows():
    with st.expander(f"{linha['titulo']}  —  ({linha['categoria']})"):
        st.write(f"**Plataforma:** {linha['plataforma']}")
        st.write(f"**Fonte:** {linha['fonte']}")
        st.write(f"**Data de publicacao:** {linha['data_publicacao']}")

        if linha["descricao"]:
            st.write("**Descrição da notícia:**")
            st.write(linha["descricao"])

        st.write(f"**Termos encontrados:** {linha['termos_encontrados']}")
        st.write(f"**Artigo do ECA:** {linha['artigo_eca']}")
        st.write(f"**O que diz:** {linha['descricao_eca']}")

        st.write("**Recomendação:**")
        st.info(linha["recomendacao"])

        st.markdown(f"[Ler notícia completa]({linha['link']})")
