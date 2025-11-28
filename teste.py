import streamlit as st

st.set_page_config(page_title = "Resultado de Avaliações da Operação", page_icon="😍")

st.markdown("""
# Bem-vindo
     Essa página terá por resultado os melhores colaboradores que fizeram essa prova

""")

st.file_uploader("Envie seu arquivo aqui", type="xlsx")


