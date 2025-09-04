import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt 

# Titre de l'application
st.title('File Uploader')
st.subheader('Import CSV File')

# Chargement du fichier
uploaded_file = st.file_uploader('Choose a CSV file', type='csv')

# Si un fichier est uploadé
if uploaded_file is not None:
        # Lecture du fichier CSV
        df = pd.read_csv(uploaded_file)

        # Affichage du DataFrame
        st.subheader('DataFrame')
        st.write(df)

        # Deux colonnes pour afficher deux graphiques côte à côte
        col1, col2 = st.columns(2)

        with col1:
            fig1 = plt.figure()
            sns.scatterplot(x='EstimatedSalary', y='Age', hue='Purchased', data=df)
            st.pyplot(fig1)

        with col2:
            fig2 = plt.figure()
            sns.histplot(x='Age',data=df)
            st.pyplot(fig2)

    
