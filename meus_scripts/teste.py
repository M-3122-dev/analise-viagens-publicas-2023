# Importa a biblioteca pandas para trabalhar com dados
import pandas as pd
import matplotlib.pyplot as plt

# Importa a biblioteca os para trabalhar com caminhos de arquivos
import os

# Pega o diretório onde o script está
caminho_script = os.path.dirname(__file__)

# Monta o caminho do arquivo CSV
caminho_dados = os.path.join(caminho_script, '..', '2023_colheta_dados_Viagens', '2023_viagem.csv')

caminho_dados_passagem = os.path.join(caminho_script, "..", '2023_colheta_dados_Viagens',"2023_Passagem.csv" )
# Lê o arquivo CSV
# encoding="Windows-1252" para ler acentos
# sep=";" porque os dados estão separados por ponto e vírgula
df_viagens = pd.read_csv(caminho_dados, encoding="Windows-1252", sep=";")

# Mostra todas as colunas sem cortar
pd.set_option('display.max_columns', None)

# Mostra a coluna "Nome do órgão superior"
print("\nColuna: Nome do órgão superior\n")
print(df_viagens['Nome do órgão superior'])

# Mostra a coluna "Valor diárias"
print("\nColuna: Valor diárias\n")
print(df_viagens['Valor diárias'])

# Mostra várias colunas ao mesmo tempo
print("\nPegando várias colunas\n")
colunas = ['Valor diárias', 'Nome do órgão superior']
print(df_viagens[colunas])

# Fazendo operações na coluna
print('\nOperações na coluna:')
print('Colocando letras maiúsculas')  
print(df_viagens['Nome do órgão superior'].str.upper())

# Mostra quantos caracteres tem cada linha
print("\nNúmero de caracteres em cada linha:")
print(df_viagens['Nome do órgão superior'].str.len())

# Troca "MINISTÉRIO" por "MIN." e deixa em maiúsculas
print("\nTrocando palavras e colocando maiúsculas:")
print(df_viagens['Nome do órgão superior'].str.upper().str.replace('MINISTÉRIO', 'MIN.'))

# Mostra duas colunas de valores
print("\nValores gastos nas viagens:")
print(df_viagens[['Valor diárias', 'Valor passagens']])

# Mostra informações gerais da tabela
print("\nInformações da tabela:")
print(df_viagens.info())

# Converte a coluna de texto para número
print("\nConvertendo valores para float")
df_viagens['Valor diárias'] = df_viagens['Valor diárias'].str.replace(',', '.').astype(float)
print(df_viagens['Valor diárias'])

# Faz o mesmo com outras colunas
df_viagens['Valor passagens'] = df_viagens['Valor passagens'].str.replace(',', '.').astype(float)
df_viagens["Valor devolução"] = df_viagens['Valor devolução'].str.replace(',', '.').astype(float)
df_viagens['Valor outros gastos'] = df_viagens['Valor outros gastos'].str.replace(',', '.').astype(float)

# Mostra informações depois da mudança
print("\nInformações atualizadas:")
print(df_viagens.info())

# Soma duas colunas
print('\nSomando diárias e passagens:')
print(df_viagens['Valor diárias'] + df_viagens['Valor passagens'])

# Cria uma coluna com o total de todas as despesas
print("\nCriando coluna com todas as despesas:")
df_viagens['Despesas'] = (
    df_viagens['Valor diárias'] +
    df_viagens['Valor passagens'] +
    df_viagens['Valor outros gastos']
)
print(df_viagens)

# Mostra quantas viagens cada cargo fez
print('\nNúmero de viagens por cargo:')
print(df_viagens['Cargo'].value_counts())

# Mostra a proporção de viagens por cargo (%)
print("\nProporção de viagens por cargo:")
print((df_viagens['Cargo'].value_counts(normalize=True) * 100)
      .rename("Proporção de viagens")
      .reset_index())

# Mostra números com duas casas decimais
pd.set_option('display.float_format', '{:.2f}'.format)

# Total de despesas por cargo, ordenado do maior para o menor
print("\nTotal de despesas por cargo:")
print(df_viagens.groupby("Cargo")['Despesas']
      .sum()
      .reset_index()
      .sort_values(by="Despesas", ascending=False))

# Cria tabela com a proporção de viagens por cargo
viagens_por_cargo = (df_viagens['Cargo'].value_counts(normalize=True) * 100) \
    .rename('Proporção de viagens').reset_index()

# Filtra cargos com mais de 1% das viagens
filtro_mais_de_1_pct = viagens_por_cargo['Proporção de viagens'] > 1
print("\nCargos com mais de 1% das viagens:")
print(viagens_por_cargo[filtro_mais_de_1_pct])

# Filtra cargos que começam com "TECNICO"
filtro_tecnico = viagens_por_cargo['Cargo'].str.startswith('TECNICO')
print("\nCargos que começam com TECNICO:")
print(viagens_por_cargo[filtro_tecnico])

# Combinando filtros
print("\nCargos técnicos com mais de 1% das viagens:")
print(viagens_por_cargo[filtro_tecnico & filtro_mais_de_1_pct])

# Cargos que gastaram mais de 10 milhões
# Cargos e uma coluna para gregar
# Despesas e a coluna para qualculcar a metrica 
gastos_totais_por_cargo = df_viagens.groupby('Cargo')['Despesas'].sum().reset_index()
print("\nCargos com mais de 10 milhões em despesas:")
print(gastos_totais_por_cargo[gastos_totais_por_cargo['Despesas'] > 10_000_000])

# Gasto médio por cargo
gastos_medio_por_cargo = df_viagens.groupby('Cargo')['Despesas'].mean().reset_index()
print("\nGasto médio por cargo (acima de 10 mil):")
print(gastos_medio_por_cargo[gastos_medio_por_cargo['Despesas'] > 10_000])

# Mostra quantos valores nulos existem na coluna Cargo
print("\nValores nulos na coluna Cargo:")
print(df_viagens['Cargo'].value_counts(dropna=False))

# Substitui valores nulos por "NÃO IDENTIFICADO"
df_viagens['Cargo'] = df_viagens['Cargo'].fillna('NÃO IDENTIFICADO')


# trabalhando com datas
print("\nTrabalhando com datas: ") 
print(df_viagens[["Período - Data de início", "Período - Data de fim"]])

# mudados de object para deta
# mudando a data do formato beasileiro para o americano 
pd.to_datetime(df_viagens["Período - Data de início"], format="%d/%m/%Y")

# fazendo esa mudança ficar permanente 
df_viagens["Período - Data de início"] = pd.to_datetime(df_viagens["Período - Data de início"], format="%d/%m/%Y")
df_viagens["Período - Data de fim"] = pd.to_datetime(df_viagens["Período - Data de fim"], format="%d/%m/%Y")

# metodos que podem ser utilizado agora que temos as datas no tipo datetime

# para saber o nome do mes 
df_viagens["Período - Data de início"].dt.month_name()

# criando uma nova coluna "mes da viagem"
df_viagens["Mês da viagem"] =df_viagens["Período - Data de início"].dt.month_name()

# vendo quantos dias levaram as viages
df_viagens["Dias da viagem"] = (
    df_viagens["Período - Data de fim"] - df_viagens["Período - Data de início"]
).dt.days

# Combinado agregação e filtros

df_viagens.groupby("Cargo").agg(despesa_media=("Despesas", "mean"))
# despesa_media e o nome da coluna que eu vou criar
# a coluna Despesas vai ser os dados iniciais para egregar
# o mean e o metodo que eu vou usar para agregar os dados 

# duração de viageem por cada um doa cargos 
df_viagens.columns = df_viagens.columns.str.strip()

df_viagens.groupby("Cargo").agg(
    despesas_media=("Despesas", "mean"), 
    duracao_media=("Dias da viagem", "mean")
    )
# crinado mais um filtro
# nese caso o nome da coluna e duracao_media
# a coluna Dias de viagem vai ser os dados iniciais para agregar
# o mean e o metodo que eu vou usar para agregar os dados 

# criando mais um de despesas totais e destinos mais frequante

(df_viagens.groupby("Cargo").agg(
    despesas_media=("Despesas", "mean"),
    duracao_media=("Dias da viagem", "mean"),
    despesas_totais=("Despesas", "sum"),
    destinos_mais_frequente=("Destinos", pd.Series.mode),
    numero_viagens=("Nome","count"),

).reset_index()
)
# pd.Series.mode e para acessar a moda(ludar que mais se repete)

# combinando modos 

df_cargos = df_viagens["Cargo"].value_counts(normalize=True).reset_index()
df_cargos.loc[df_cargos["proportion"] > 0.01, 'Cargo']

# o metodo loc é usado para selecionar linhas e colunas em um DataFrame usando rótulos (labels)
# o .loc ja deixa filtrar e acessar uma coluna do meu interese

df_viagens_consolidado = (
    df_viagens.groupby("Cargo").agg(
    despesas_media=("Despesas", "mean"),
    duracao_media=("Dias da viagem", "mean"),
    despesas_totais=("Despesas", "sum"),
    destinos_mais_frequente=("Destinos", pd.Series.mode),
    n_viagens=("Nome","count"),
).reset_index()
)

cargos_relevantes = df_cargos.loc[df_cargos["proportion"] > 0.01, "Cargo"]

filtro = df_viagens_consolidado["Cargo"].isin(cargos_relevantes)
# o metodo isin verifica quais cagos da tabela grande esta em cargos_relevante

df_final = df_viagens_consolidado[filtro]

# ordenando por n_viagens
# Ordenando o DataFrame final pelo número de viagens em ordem decrescente
df_final = df_final.sort_values("n_viagens", ascending=False)

# -------------------- Gráfico com pandas --------------------
# kind é para falar qual tipo de gráfico, nesse caso é um gráfico de barra
df_final.plot(x="Cargo", y="n_viagens", kind="bar")
plt.show()

# -------------------- Gráfico com matplotlib --------------------
import matplotlib.pyplot as plt

# fig e ax são dois conceitos no matplotlib
# fig é a figura inteira
# ax é a região onde vamos plotar o gráfico
# eles são separados porque podemos ter vários ax dentro de uma mesma fig
# figsize define o tamanho da figura
fig, ax = plt.subplots(figsize=(16,6))

# barh para criar barras horizontais
# color define a cor das barras (hexadecimal precisa do #)
ax.barh(df_final["Cargo"], df_final["n_viagens"], color="#3dca9b")  # aqui a gente pede para plotar um gráfico de barras horizontais

ax.invert_yaxis()  # inverte o eixo Y para que o maior valor fique no topo

# cor de fundo do gráfico (hexadecimal precisa do #)
ax.set_facecolor("#3b3b47")

# título superior da figura
fig.suptitle('Viagens por cargo público (2023)', fontsize=14, fontweight="bold")

# colocando um texto dentro da figura
plt.figtext(0.65, 0.89, "Fonte: Portal da Transparência")
# linhas de grade no gráfico
# color define a cor da linha
# linestyle define o estilo da linha
# linewidth define a espessura da linha
plt.grid(color="gray", linestyle='--', linewidth=0.5)

# tamanho da legenda do eixo Y
plt.yticks(fontsize=8)

# rótulo do eixo X
plt.xlabel("Número de viagens")

# exibe o gráfico
plt.show()


# Análise exploratória de dados com gráficos
fig, ax = plt.subplots(figsize=(16,6))  # Cria uma figura e um eixo para o gráfico, definindo o tamanho

# Cria um gráfico de dispersão (scatter plot) com os dados de dias da viagem (x) e despesas (y)
# O parâmetro alpha controla a transparência dos pontos (0 = invisível, 1 = opaco)
ax.scatter(df_viagens["Dias da viagem"], df_viagens["Despesas"], alpha=0.2)
plt.show()
# Definição de limites dos eixos (descomentando se quiser fixar os intervalos)
# ax.set_xlim(0, 100)   # Limite do eixo X: de 0 a 100 dias
# ax.set_ylim(0, 25_000) # Limite do eixo Y: de 0 a 25.000 em despesas

# Verifica quantas viagens têm despesas acima de 175.000
# O resultado será a contagem de True (maior que 175.000) e False (menor ou igual a 175.000)
(df_viagens["Despesas"] > 175_000).value_counts()

# Cria um filtro para selecionar apenas as viagens com despesas acima de 175.000
filtro = df_viagens["Despesas"] > 175_000
print(df_viagens[filtro])  # Exibe as linhas da tabela que atendem ao filtro

# Lê os dados de passagens aéreas a partir de outro arquivo CSV
# encoding="Windows-1252" → usado para decodificar caracteres especiais (acentos, cedilhas)
# sep=';' → indica que o separador de colunas é ponto e vírgula
# decimal=',' → indica que as casas decimais estão separadas por vírgula
df_passagens = pd.read_csv(caminho_dados_passagem, encoding="Windows-1252", sep=';', decimal=',')
print(df_passagens)  # Mostra a tabela de passagens carregada

# Busca a relação entre as tabelas de viagens e passagens
# Aqui filtramos as passagens que correspondem a um identificador específico de processo de viagem
print(df_passagens[df_passagens["Identificador do processo de viagem"] == 19194886])
