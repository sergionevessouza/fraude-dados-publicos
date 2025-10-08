# 💳 Detecção de Fraudes em Transações Financeiras

Este projeto utiliza dados públicos simulados para construir um sistema de detecção de fraudes em transações financeiras. Ele inclui:

- 📊 Análise exploratória (EDA)
- 🧠 Modelagem preditiva com Random Forest e XGBoost
- ⚖️ Balanceamento com SMOTE
- 📈 Dashboard interativo com Streamlit

---

## 📂 Estrutura do Projeto

plaintext
fraude-dados-publicos/
├── data/                  # Dataset original
├── notebooks/             # EDA e modelagem
├── dashboard/             # App Streamlit
├── requirements.txt       # Dependências
└── README.md              # Este arquivo


## 📂 Estrutura do Projeto

- `data/`: contém o dataset original do Kaggle.
- `notebooks/`: notebooks de EDA e modelagem.
- `dashboard/`: aplicação interativa em Streamlit.
- `requirements.txt`: dependências do projeto.

## 📊 Fontes de Dados

- [Dataset de Cartão de Crédito - Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- [Relatório da CVM sobre fraudes financeiras](https://www.gov.br/cvm/pt-br/centrais-de-conteudo/publicacoes/pesquisas/relatorio-pesquisa-fraudes-fin.pdf)

## 🧪 Modelos Utilizados

- Random Forest
- XGBoost
- SMOTE para balanceamento de classes

## 📈 Dashboard Interativo

O dashboard permite:
- Filtrar transações por valor, hora e suspeita de fraude
- Visualizar transações em mapa geográfico
- Analisar padrões temporais e valores
- Consultar tabela dinâmica de transações

## 🚀 Como Executar

```bash
# Instale as dependências
pip install -r requirements.txt

# Execute o dashboard
streamlit run dashboard/app.py

-----------------------------------------------------------------------------------
