import streamlit as st
import pandas as pd
import numpy as np
import random

# Gerar dados fictícios
np.random.seed(42)
produtos = ['Notebook', 'Smartphone', 'Tablet', 'Monitor', 'Teclado']
regioes = ['Sudeste', 'Sul', 'Nordeste', 'Centro-Oeste', 'Norte']
meses = pd.date_range(start='2023-01-01', periods=12, freq='M')

dados = []
for mes in meses:
    for produto in produtos:
        for regiao in regioes:
            unidades = np.random.randint(20, 200)
            preco_unitario = np.random.uniform(500, 5000)
            receita = unidades * preco_unitario
            dados.append({
                'Data': mes,
                'Produto': produto,
                'Região': regiao,
                'Unidades Vendidas': unidades,
                'Receita': round(receita, 2)
            })

df = pd.DataFrame(dados)

# Interface Streamlit
st.title("📊 Dashboard de Vendas Fictícias")

# Filtros
produto_selecionado = st.selectbox("Selecione o produto:", produtos)
regiao_selecionada = st.multiselect("Selecione a(s) região(ões):", regioes, default=regioes)

df_filtrado = df[(df['Produto'] == produto_selecionado) & (df['Região'].isin(regiao_selecionada))]

# KPIs
st.metric("Receita Total", f"R$ {df_filtrado['Receita'].sum():,.2f}")
st.metric("Unidades Vendidas", int(df_filtrado['Unidades Vendidas'].sum()))

# Gráfico de Receita por Mês
st.subheader("Receita Mensal")
receita_mensal = df_filtrado.groupby('Data')['Receita'].sum()
st.line_chart(receita_mensal)

# Tabela de dados
st.subheader("Dados Detalhados")
st.dataframe(df_filtrado)
