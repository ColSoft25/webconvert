import streamlit as st
from  back_end import grandezze, dammi_grandezze

st.title(":red[Convertitore tra grandezze fisiche]")

grandezza_fisica = st.sidebar.radio("**Seleziona una grandezza**", dammi_grandezze(grandezze),format_func=lambda x: x.nome)
valore_da_convertire = st.number_input("**Inserisci il valore da convertire**", value=1.0, step=0.1)
colonna_unità_da, colonna_unità_a = st.columns(2)   
da_unita = colonna_unità_da.selectbox("**Seleziona l'unità di partenza**", grandezza_fisica.lista_unita, format_func=lambda x: x.nome)
a_unita = colonna_unità_a.selectbox("**Seleziona l'unità di destinazione**", grandezza_fisica.lista_unita, format_func=lambda x: x.nome, index=1)

if st.button("Converti"):
    valore_in_std = valore_da_convertire * da_unita.valore_in_std
    valore_convertito = valore_in_std / a_unita.valore_in_std

    colonna_valore_da_convertire, colonna_valore_convertito = st.columns(2) 
    colonna_valore_da_convertire.metric("DA:", f"{valore_da_convertire} {da_unita.simbolo}",delta=None)
    colonna_valore_convertito.metric("A:", f"{valore_convertito:.2f} {a_unita.simbolo}",delta=None)
    #st.success(f"{valore_da_convertire} {da_unita.simbolo} corrispondono a {valore_convertito} {a_unita.simbolo}")