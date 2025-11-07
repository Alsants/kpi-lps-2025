import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="KPI LPS 2025", layout="wide")

st.image("https://files.oaiusercontent.com/file_00000000c834720ebf7429adb50a3b24.png", width=180)
st.title("📊 KPI LPS 2025")

sheet_url = "https://docs.google.com/spreadsheets/d/1203hvDFB1YX36-DbsT7mzBi8FXpAmrcL1QuleSKs4sc/export?format=csv"
df = pd.read_csv(sheet_url)
df.columns = df.columns.str.strip()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Exportações", f"{len(df)}")
col2.metric("Faturamento Total (USD)", f"${df['Valor'].sum():,.2f}")
col3.metric("Tempo Médio de Embarque", "5 dias")
col4.metric("Volume Total (kg)", f"{df['Peso'].sum():,.0f}")
col5.metric("Metas Atingidas", "92%")

st.markdown("---")

if "País" in df.columns:
    fig1 = px.bar(df.groupby("País")["Valor"].sum().reset_index(),
                  x="País", y="Valor", title="Faturamento por País (USD)",
                  color="País", text_auto=".2s")
    st.plotly_chart(fig1, use_container_width=True)

if "Data" in df.columns:
    df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
    df["Mês"] = df["Data"].dt.to_period("M").astype(str)
    fig2 = px.line(df.groupby("Mês")["Valor"].sum().reset_index(),
                   x="Mês", y="Valor", title="Evolução Mensal de Faturamento",
                   markers=True)
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("### 🏢 LPS Logística — Dashboard Automático via Google Sheets")
