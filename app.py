import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv('vehicles_us.csv')

st.header('Anuncios de vehículos en EE. UU.')

build_histogram = st.checkbox('Construir un histograma')

if build_histogram:
    st.write('Construir un histograma para la columna odómetro')
    fig_hist = px.histogram(df, x='odometer', title='Distribución del kilometraje')
    st.plotly_chart(fig_hist, use_container_width=True)

build_scatter = st.checkbox('Construir un gráfico de dispersión')

if build_scatter:
    st.write('Construir un gráfico de dispersión de precio vs. odómetro')
    fig_scatter = px.scatter(df, x='odometer', y='price', title='Precio vs. Kilometraje')
    st.plotly_chart(fig_scatter, use_container_width=True)