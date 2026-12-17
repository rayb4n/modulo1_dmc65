import streamlit as st
import numpy as np

st.title("Python for Analitycs Ed. 65")
st.sidebar.image("DMC.png",width= 200)

st.sidebar.title("Parámetros")
st.write("Elaborado por: Carlos Carrillo")
st.image("Python_logo.png", width= 300)

modulo = st.sidebar.selectbox("Selecione un módulo", ["Listas", "Arreglos","Funciones", "POO"])

if modulo == "Listas":
  
  inicio_lista = st.number_input("Ingrese el valor inicial del rango de su lista", value = 0)
  fin_lista = st.number_input("Ingrese el valor final del rango de su lista", value = 10)
  lista = list(range(inicio_lista, fin_lista))
  st.write(lista)

elif modulo == "Arreglos":
  st.write("Se encuentra en el módulo de arreglos")

  inicio_arreglo = st.number_input("Ingrese el valor inicial del rango de su arreglo",  min_value = 0 , max_value =100, value = 0)
  fin_arreglo = st.number_input("Ingrese el valor final del rango de su arreglo",  min_value = 0 , max_value =1000, value = 10)
  step_arreglo = st.slider("Seleccione el step de su arreglo", min_value = 0 , max_value =10 , value = 1)
  arreglo = np.arange(inicio_arreglo, fin_arreglo, step_arreglo)
  st.write(arreglo)
  

elif modulo == "Funciones":
  st.write("Se encuentra en el módulo de funciones")
else:
  st.write("Se encuentra en el módulo de POO")
