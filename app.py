import streamlit as st

st.set_page_config(
    page_title="FinanceCore Dashboard",
    layout="wide"
)

st.title("🏦 FinanceCore Dashboard")
st.write("Bienvenue dans le dashboard analytique")

st.info("Utilise le menu à gauche pour naviguer entre les pages :")
st.markdown("""
- 📊 Vue Exécutive  
- ⚠️ Analyse des Risques
""")