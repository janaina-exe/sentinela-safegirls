# Sentinela SafeGirls

Ferramenta que monitora noticias publicas sobre riscos a seguranca
digital de meninas em plataformas como Discord, TikTok, Instagram,
YouTube e Roblox. O sistema busca noticias, identifica palavras-chave
relacionadas a grooming, aliciamento, exploracao sexual e cyberbullying,
relaciona esses casos com artigos do Estatuto da Crianca e do
Adolescente (ECA) e apresenta tudo em um painel.

## Estrutura do projeto

```
sentinela_safegirls/
├── config.py           # plataformas monitoradas e configuracoes gerais
├── criterios_eca.csv   # palavras-chave + artigo do ECA correspondente
├── banco.py             # criacao, consulta e gravacao no SQLite
├── coletor.py            # busca noticias via RSS do Google Noticias
├── classificador.py     # le o CSV e classifica as noticias coletadas
├── painel.py             # dashboard em Streamlit
├── main.py               # roda a coleta
├── requirements.txt
└── README.md
```

## Como rodar

1. Crie um ambiente virtual (recomendado):

```
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac
```

2. Instale as dependencias:

```
pip install -r requirements.txt
```

3. Rode a coleta de noticias:

```
python main.py
```

Isso cria o arquivo `noticias.db` (banco SQLite) e o preenche com as
noticias encontradas que batem com os criterios do `criterios_eca.csv`.

4. Abra o painel:

```
streamlit run painel.py
```

## Como funciona

1. **Coleta**: para cada palavra-chave do `criterios_eca.csv`, combinada
   com cada plataforma monitorada, o `coletor.py` busca noticias
   recentes no RSS de busca do Google Noticias.
2. **Classificacao**: o `classificador.py` verifica se o titulo/resumo
   de cada noticia contem algum dos termos cadastrados e, se sim, marca
   a categoria de risco e o artigo do ECA correspondente.
3. **Armazenamento**: as noticias classificadas sao salvas no
   `noticias.db`, usando o link da noticia como identificador unico
   (rodar a coleta varias vezes nao gera duplicata).
4. **Painel**: o `painel.py` le o banco e mostra metricas, graficos por
   categoria/plataforma e a lista detalhada de noticias, com link para a
   fonte original.

## Atualizando os criterios de busca

Para adicionar, remover ou ajustar palavras-chave, basta editar o
`criterios_eca.csv` (pode abrir no Excel/Google Sheets). Nao e
necessario mexer em nenhum arquivo `.py` pra isso. Cada linha do CSV
segue o formato:

```
categoria,termo,artigo_eca,descricao_eca
```

## Limitacoes conhecidas

- A classificacao e feita por busca de palavras-chave, nao por
  aprendizado de maquina. Isso significa que pode haver falsos
  positivos (noticia marcada como risco sem realmente ser) e falsos
  negativos (noticia relevante que nao usa nenhum dos termos
  cadastrados). Para o escopo do projeto, essa abordagem foi escolhida
  por ser simples de auditar e de explicar.
- A busca depende do RSS publico do Google Noticias, que pode limitar
  ou atrasar resultados dependendo do volume de requisicoes.

## Sobre o projeto

O Sentinela SafeGirls tem finalidade de conscientizacao e
acompanhamento de noticias ja publicadas pela imprensa. Ele nao coleta
nenhum dado pessoal de criancas ou adolescentes -- apenas noticias
publicas relacionadas ao tema.
