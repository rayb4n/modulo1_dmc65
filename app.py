import streamlit as st

st.title("Python for Analitycs Ed. 65")
st.sidebar.image("DMC.png", width= 200)

st.sidebar.title("Parámetros")
st.write("Elaborado por: Julio Motta")
st.image("Python_logo.png", width= 300)


inicio_lista = st.number_input("Ingrese el valor inicial del rango de su lista", value = 0)
fin_lista = st.number_input("Ingrese el valor final del rango de su lista", value = 10)
lista = list(range(inicio_lista, fin_lista))
st.write(lista)

st.sidebar.selectbox("Selecione un módulo", ["Listas", "Arreglos","Funciones", "POO"])
