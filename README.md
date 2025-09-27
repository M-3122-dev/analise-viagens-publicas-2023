# Análise de Viagens e Despesas de Órgãos Públicos (2023)

## Descrição
Este projeto realiza uma **análise exploratória de dados** sobre viagens realizadas por órgãos públicos em 2023.  
O objetivo é entender:
- Quantas viagens foram realizadas por cargo;
- Despesas médias e totais por cargo;
- Duração média das viagens;
- Destinos mais frequentes.

A análise utiliza Python, pandas e matplotlib para manipulação e visualização dos dados.

## Funcionalidades
- Leitura de arquivos CSV com dados de viagens e passagens.  
- Tratamento de dados:
  - Conversão de valores monetários de string para float;
  - Conversão de datas de formato brasileiro para datetime;
  - Substituição de valores nulos.  
- Cálculo de **despesas totais e médias**, número de viagens por cargo.  
- Identificação de **cargos relevantes** (mais de 1% das viagens).  
- Criação de **gráficos de barras horizontais** e **scatter plot** para análise visual.  
- Criação de novas colunas derivadas, como **mês da viagem** e **dias de viagem**.

## Tecnologias Utilizadas
- Python 3.x  
- pandas  
- matplotlib  

## Estrutura do Projeto
.
├── 2023_colheta_dados_Viagens/
│ ├── 2023_viagem.csv
│ └── 2023_Passagem.csv
├── main.py
└── README.md

## Fonte dos Dados
- Portal da Transparência - Governo Federal (2023)
