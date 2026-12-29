import pandas as pd
import plotly.express as px
import streamlit as st

# Carrega o conjunto de dados
car_data = pd.read_csv('vehicles.csv')

# Cabeçalho do aplicativo
st.header('Análise Exploratória de Dados - Anúncios de Carros')

# Botão para criar o histograma
hist_button = st.button('Criar histograma')

if hist_button:
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig, use_container_width=True)

# Botão para criar o gráfico de dispersão
scatter_button = st.button('Criar gráfico de dispersão')

if scatter_button:
    st.write('Criando um gráfico de dispersão para quilometragem vs. preço')
    fig = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig, use_container_width=True)