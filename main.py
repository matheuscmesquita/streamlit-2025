import streamlit as st
import pandas as pd

st.set_page_config(page_title = "Meu ovo", page_icon="🥚")

st.markdown(
"""
# Boas Vindas!

## Nosso APP Financeiro!

Espero que você curta a experiência da uma das nossas soluções para organização financeira!
""")

# Widget de upload de dados
file_upload = st.file_uploader("Insira o seu arquivo aqui", type="csv")

#Verifica se algum arquiovo foi feito upload
if file_upload:

    #Leitura dos dados
    df = pd.read_csv(file_upload)
    df["Data"] = pd.to_datetime(df["Data"], format = "%d/%m/%Y").dt.date

   

    #Exibição dos dados no App
    exp1 = st.expander("Dados Brutos")
    columns_fmr = {"Valor":st.column_config.NumberColumn("Valor", format="R$ %f")}
    exp1.dataframe(df, hide_index=True, column_config=columns_fmr)

    #Visão Instituição
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table (index = "Data", columns = "Instituição", values = "Valor")
    
    #Declaração das abas
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Distribuição"])

    #Dados pivotados
    with tab_data:
        st.dataframe(df_instituicao)

    #Gráfico de linha com histórico
    with tab_history:
        st.line_chart(df_instituicao)

     
    with tab_share:

        #Filtro de data do gráfico de colunas
        date = st.date_input("Data para distribuição", 
                      min_value=df_instituicao.index.min(), 
                      max_value=df_instituicao.index.max())
        
        if date not in df_instituicao.index:
            st.warning("Entre com uma data válida")

        #Gráfico de colunas com a distribuição da data selecionada no filtro
        else:
            st.bar_chart(df_instituicao.loc[date])

    #Não tem arquivos...
