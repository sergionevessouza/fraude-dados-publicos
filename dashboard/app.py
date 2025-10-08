import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Carregando os dados
df = pd.read_csv("data/creditcard.csv")

# Simulando localização (para fins de visualização)
np.random.seed(42)
df["Latitude"] = np.random.uniform(-23.7, -23.5, size=len(df))
df["Longitude"] = np.random.uniform(-46.7, -46.5, size=len(df))

# Criando coluna de hora
df["Hour"] = df["Time"] / 3600

# Título
st.title("🔍 Dashboard de Detecção de Fraudes")

# Filtros
st.sidebar.header("Filtros")
valor_min, valor_max = st.sidebar.slider("Valor da Transação", 0.0, 2500.0, (0.0, 2500.0))
hora_min, hora_max = st.sidebar.slider("Hora da Transação", 0.0, 48.0, (0.0, 48.0))
fraude_only = st.sidebar.checkbox("Mostrar apenas transações suspeitas", value=True)

# Aplicando filtros
df_filtrado = df[
    (df["Amount"] >= valor_min) &
    (df["Amount"] <= valor_max) &
    (df["Hour"] >= hora_min) &
    (df["Hour"] <= hora_max)
]

if fraude_only:
    df_filtrado = df_filtrado[df_filtrado["Class"] == 1]

# Métricas
st.metric("Total de Transações Filtradas", len(df_filtrado))
st.metric("Transações Suspeitas", df_filtrado["Class"].sum())

# Gráfico de dispersão geográfica
st.subheader("🗺️ Mapa de Transações")
fig_map = px.scatter_mapbox(
    df_filtrado,
    lat="Latitude",
    lon="Longitude",
    color="Class",
    zoom=10,
    height=400,
    mapbox_style="open-street-map",
    hover_data=["Amount", "Hour"]
)
st.plotly_chart(fig_map)

# Gráfico de valor por hora
st.subheader("📈 Valor das Transações por Hora")
fig_valor = px.scatter(
    df_filtrado,
    x="Hour",
    y="Amount",
    color="Class",
    labels={"Hour": "Hora", "Amount": "Valor"},
    title="Distribuição de Valores ao Longo do Tempo"
)
st.plotly_chart(fig_valor)

# Tabela de transações
st.subheader("📋 Tabela de Transações")
st.dataframe(df_filtrado[["Time", "Amount", "Class", "Latitude", "Longitude"]].reset_index(drop=True))
