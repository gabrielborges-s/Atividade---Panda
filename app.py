import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard de Vendas - Atividade Pandas", layout="wide")

st.title("Dashboard de Análise de Dados (Pandas + Streamlit)")
st.write("Disciplina: Exploração Digital e Fundamentos Tecnológicos")

st.caption(
    "Obs.: Como o arquivo 'datasets' disponibilizado na atividade estava vazio (0 KB), "
    "foi utilizada uma base CSV de exemplo gerada com apoio de IA (datasets/vendas_tecnologia.csv) para testar o dashboard."
)

# Carregando os dados com pandas
arquivo_csv = "datasets/vendas_tecnologia.csv"
arquivo_upload = st.sidebar.file_uploader("Carregar outro CSV (opcional)", type=["csv"])

if arquivo_upload is not None:
    df = pd.read_csv(arquivo_upload)
else:
    df = pd.read_csv(arquivo_csv)

# Tratando data e garantindo valor_total
if "data" in df.columns:
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

if "valor_total" not in df.columns and {"quantidade", "valor_unitario"}.issubset(df.columns):
    df["valor_total"] = df["quantidade"] * df["valor_unitario"]

# Filtros laterais
st.sidebar.subheader("Filtros")
df_filtrado = df.copy()

if "categoria" in df_filtrado.columns:
    categorias = sorted(df_filtrado["categoria"].dropna().unique())
    cat_selecionadas = st.sidebar.multiselect("Categoria", categorias, default=categorias)
    df_filtrado = df_filtrado[df_filtrado["categoria"].isin(cat_selecionadas)]

if "regiao" in df_filtrado.columns:
    regioes = sorted(df_filtrado["regiao"].dropna().unique())
    reg_selecionadas = st.sidebar.multiselect("Região", regioes, default=regioes)
    df_filtrado = df_filtrado[df_filtrado["regiao"].isin(reg_selecionadas)]

# Resumo principal
col1, col2, col3 = st.columns(3)
col1.metric("Registros", len(df_filtrado))

if "quantidade" in df_filtrado.columns:
    col2.metric("Itens vendidos", int(df_filtrado["quantidade"].sum()))

if "valor_total" in df_filtrado.columns:
    total_faturado = df_filtrado["valor_total"].sum()
    col3.metric("Faturamento total", f"R$ {total_faturado:,.2f}")

st.markdown("---")

# Gráficos
graf1, graf2 = st.columns(2)

with graf1:
    if {"categoria", "valor_total"}.issubset(df_filtrado.columns):
        st.subheader("Faturamento por Categoria")
        por_categoria = df_filtrado.groupby("categoria")["valor_total"].sum().sort_values(ascending=False)
        st.bar_chart(por_categoria)

with graf2:
    if {"data", "valor_total"}.issubset(df_filtrado.columns):
        st.subheader("Vendas ao longo do tempo")
        por_data = df_filtrado.groupby("data")["valor_total"].sum()
        st.line_chart(por_data)

st.subheader("Dados da tabela")
st.dataframe(df_filtrado, use_container_width=True)
