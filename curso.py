import streamlit as st
import pandas as pd

# Configurações iniciais
st.set_page_config(page_title="Meu Dashboard", layout="wide")
st.title("📊 Painel de Vendas Semanal")

# 1. Criando os nossos dados (O Pandas entra em ação)
dados = {
    "Dias da Semana": ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"],
    "Faturamento (R$)": [1500, 2300, 1900, 3100, 4500, 5200, 3800],
    "Despesas (R$)": [800, 900, 850, 1200, 1500, 2000, 1100]
}

# Transformamos em Tabela
tabela_vendas = pd.DataFrame(dados)
# Usamos os dias da semana como o índice principal do gráfico
tabela_vendas = tabela_vendas.set_index("Dias da Semana")

# 2. Mostrando os "Cards" de Resumo
st.subheader("Resumo Financeiro")
col1, col2, col3 = st.columns(3)

# Calculando os totais matematicamente
total_faturamento = tabela_vendas["Faturamento (R$)"].sum()
total_despesas = tabela_vendas["Despesas (R$)"].sum()
lucro = total_faturamento - total_despesas

with col1:
    st.metric(label="Faturamento Total", value=f"R$ {total_faturamento}")
with col2:
    st.metric(label="Despesas Totais", value=f"R$ {total_despesas}")
with col3:
    st.metric(label="Lucro Líquido", value=f"R$ {lucro}")

# 3. Desenhando os Gráficos na tela!
st.write("---")
st.subheader("Evolução Diária")

col_grafico1, col_grafico2 = st.columns(2)

with col_grafico1:
    st.write("Gráfico de Linha (Tendência)")
    # Um simples comando cria o gráfico interativo!
    st.line_chart(tabela_vendas)

with col_grafico2:
    st.write("Gráfico de Barras (Comparação)")
    st.bar_chart(tabela_vendas)