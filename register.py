import datetime
import streamlit as st
import pandas as pd
def registrar(fecha_registro, nombre, carrera, edad):
    nueva_fila={
       "Fecha Regitro":fecha_registro,
       "Nombre":nombre,
       "Carrera":carrera,
       "Edad":edad
    }
    st.session_state.table_data=pd.concat(
        [st.session_state.table_data,
         pd.DataFrame([nueva_fila])],
         ignore_index=True
    )

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Fecha Regitro","Nombre","Carrera","Edad"]
    )    

st.title("Registro de Alumno 2026")    

with st.form("producto_form"):
    fecha_registro = st.date_input("Seleccione la fecha de registro", datetime.date(2026, 1, 1))
    nombre=st.text_input("Ingrese su Nombre")
    carrera = st.selectbox(
    "Seleccione su Carrera",
    ("Ingenieria Sistemas", "Abogacia", "Licenciaturaa en Empresas"),)
    edad=st.number_input("Ingrese su Edad")
    #producto_nombre=st.text_input("Ingrese el nombre del producto")

    subtotal_button=st.form_submit_button("Registrar Alumno")

if subtotal_button:
    registrar(fecha_registro,nombre,carrera, edad)

st.dataframe(st.session_state.table_data)    