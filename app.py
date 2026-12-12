# Importamos las bibliotecas necesarias
import streamlit as st
import pandas as pd
import plotly.express as px

# Cargamos el conjunto de datos
car_data = pd.read_csv('vehicles_us.csv')

# Agregamos un título a la aplicación
st.header('Análisis de anuncios de vehículos')

# Creamos un botón para generar un histograma
hist_button = st.button('Construir histograma')

# Asignamos la condición para generar el histograma cuando el usuario presione el botón
if hist_button:
    # Creamos un histograma de la variable 'price'
    fig = px.histogram(
        car_data,
        x='price',
        title='Distribución de precios de los vehículos'
    )

    # Mostramos el gráfico en la aplicación
    st.plotly_chart(fig, use_container_width=True)

# Creamos un botón para generar un gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

# Asignamos la condición para generar el gráfico de dispersión cuando el usuario presione el botón
if scatter_button:
    # Creamos un gráfico de dispersión
    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Relación entre el kilometraje y el precio de los vehículos'
    )

    # Mostramos el gráfico en la aplicación
    st.plotly_chart(fig, use_container_width=True)
