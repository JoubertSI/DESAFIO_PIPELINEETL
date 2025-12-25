# Pipeline ETL com Python e IA Generativa 🚀

Projeto desenvolvido como parte do Bootcamp Santander Dev Week 2023. O objetivo é construir um pipeline de dados ETL (Extract, Transform, Load) para gerar mensagens de marketing personalizadas utilizando Inteligência Artificial.

## 🛠 Tecnologias Utilizadas
* **Python**: Linguagem principal.
* **Pandas**: Para manipulação de dados (Extração e Carregamento).
* **OpenAI API**: Para transformação dos dados (Geração de texto via GPT).

## Workflow do Projeto
1.  **Extract**: Leitura de arquivo CSV contendo dados de clientes (`SDW2023.csv`).
2.  **Transform**: Enriquecimento dos dados utilizando a API do ChatGPT para criar frases personalizadas sobre investimentos.
3.  **Load**: Salvamento dos dados transformados em um novo arquivo CSV (`SDW2023_ENRICHED.csv`).

## Como Executar
1. Instale as dependências:
   `pip install pandas openai`
2. Configure sua API Key no script.
3. Execute: `python etl_csv.py`