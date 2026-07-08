# main.py
# Ponto de entrada: garante que o banco existe e dispara a coleta.

from banco import criar_tabela, contar_noticias
from coletor import coletar_e_salvar

if __name__ == "__main__":
    print("Preparando banco de dados...")
    criar_tabela()

    print("Buscando noticias publicas...\n")
    coletar_e_salvar()

    print(f"\nTotal de noticias no banco agora: {contar_noticias()}")
    print("Rode 'streamlit run painel.py' para ver o painel.")
