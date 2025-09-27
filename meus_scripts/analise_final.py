import pandas as pd
import os
import matplotlib.pyplot as plt

# Obtendo o diretório onde o script está
caminho_script = os.path.dirname(__file__)
caminho_dados = os.path.join(caminho_script, '..', '2023_colheta_dados_Viagens', '2023_viagem.csv')

# Mostra todas as colunas
pd.set_option('display.max_columns', None)
# Define o formato de exibição de números decimais com duas casas
pd.set_option('display.float_format', '{:.2f}'.format)

# Lê o arquivo CSV, considerando encoding, separador e decimal
df_viagens = pd.read_csv(caminho_dados, encoding='Windows-1252', sep=';', decimal=',')

# Criando uma nova coluna de despesas
df_viagens['Despesas'] = df_viagens['Valor diárias'] + df_viagens['Valor passagens'] + df_viagens['Valor outros gastos']

# Substituindo valores nulos na coluna "Cargo"
df_viagens['Cargo'] = df_viagens['Cargo'].fillna("NÃO IDENTIFICADO")

# Convertendo colunas de datas para datetime
df_viagens["Período - Data de início"] = pd.to_datetime(df_viagens["Período - Data de início"], format="%d/%m/%Y")
df_viagens["Período - Data de fim"] = pd.to_datetime(df_viagens["Período - Data de fim"], format="%d/%m/%Y")

# Criando novas colunas derivadas das datas
df_viagens["Mês da viagem"] = df_viagens["Período - Data de início"].dt.month_name()
df_viagens["Dias de viagem"] = (df_viagens["Período - Data de fim"] - df_viagens["Período - Data de início"]).dt.days

# Criando tabela consolidada por cargo
df_viagens_consolidado = (
    df_viagens.groupby("Cargo").agg(
        despesas_media=("Despesas", "mean"),
        duracao_media=("Dias de viagem", "mean"),
        despesas_totais=("Despesas", "sum"),
        destino_mais_frequente=("Destinos", pd.Series.mode),
        n_viagens=("Nome", "count")
    ).reset_index().sort_values(by='despesas_totais', ascending=False)
)

# Filtrando tabela consolidada por cargos relevantes (> 1% das viagens)
df_cargo = df_viagens["Cargo"].value_counts(normalize=True).reset_index()
cargos_relevantes = df_cargo.loc[df_cargo["proportion"] > 0.01, "Cargo"]
filtro = df_viagens_consolidado["Cargo"].isin(cargos_relevantes)

# Obtendo a tabela final - consolidada e filtrada
df_final = df_viagens_consolidado[filtro].sort_values(by='n_viagens', ascending=False)

# Ordenando a tabela final pelo número de viagens
df_final = df_final.sort_values("n_viagens", ascending=False)

# Criando um gráfico de barras horizontais
fig, ax = plt.subplots(figsize=(16,6))
ax.barh(
    df_final["Cargo"],
    df_final["n_viagens"],
    color="#3dca9b"
)
ax.invert_yaxis()  # Inverte o eixo Y para que o maior valor fique no topo
ax.set_facecolor("#626266")  # Define a cor de fundo do gráfico

# Título e informações do gráfico
fig.suptitle("Viagens por cargo público (2023)", fontsize=14, fontweight="bold")
plt.figtext(0.65, 0.89, "Fonte: Portal da Transparência")
plt.grid(color="gray", linestyle='--', linewidth=0.5)
plt.yticks(fontsize=8)
plt.xlabel("Número de viagens")
plt.show()

# Análise exploratória de dados com gráfico de dispersão
fig, ax = plt.subplots(figsize=(16,6))
ax.scatter(df_viagens["Dias de viagem"], df_viagens["Despesas"], alpha=0.2)
plt.show()
