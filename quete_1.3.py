
import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_authenticator import Authenticate
import pandas as pd
from streamlit_option_menu import option_menu

df_comptes=pd.read_csv("comptes.csv") # lecture du fichier csv créé avec les données utilisateurs





compte_uti= {"usernames" : {}} #création d'un dictionnaire avec valeurs qui seront ratachés à la boucle

for index, row in df_comptes.iterrows()  :  #permet d'interroger les lignes du dataframe et converti df pandas pour stream lit authentificator
    compte_uti["usernames"][row["name"]]={
        "name" : row["name"],
        "password": row["password"],
        "email": row["email"],
        "failed_login_attemps": row["failed_login_attemps"],
        "logged_in": row["logged_in"],
        "role": row["role"],

    }

authenticator = Authenticate(
    compte_uti,  # Les données des comptes
    "cookie name",         # Le nom du cookie, un str quelconque
    "cookie key",          # La clé du cookie, un str quelconque
    30,                    # Le nombre de jours avant que le cookie expire
)
  


authenticator.login()  # Affichage du formulaire de connexion 

def accueil():
    st.title("Bienvenue sur ma page d'accueil")
    st.write("Contenu réservé aux utilisateurs connectés")
    st.image("data:image/jpeg;base64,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")

def album():
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://trans-shirt.fr/cdn/shop/files/CHATMENERVEZOOMMCFROSE_600x600.jpg")
    with col2:
        st.image("https://lh5.googleusercontent.com/proxy/Ds0-uZJg9DcgcBporCOUCiQQghjmbbjkBkEJ-Ma4f-7L2dkGOqtOm_TBS50MoSkEdW7VzUCIqVEj0pPb77meBD4LS4IZ36PfG4Hn1UU")
    with col3:
        st.image("https://griffedamour.com/cdn/shop/articles/ChatGPT_Image_14_fevr._2026_13_29_50_a5bdeaa5-2d93-402f-9872-883fcae30e61.webp?v=1771243663")
   


if st.session_state["authentication_status"]:
    
    with st.sidebar:
        authenticator.logout("Déconnexion")
        st.write(f"Bienvenue *{st.session_state['name']}*")
        selection = option_menu(
            menu_title=None,
            options=["Accueil", "Les photos de mon chat"]
        )
    
    # Contenu de la page principale selon le menu choisi
    if selection == "Accueil":
        accueil()
    elif selection == "Les photos de mon chat":
        st.title("voici les photos de mes chats")
        st.write(album())

elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")

elif st.session_state["authentication_status"] is None:
    st.warning("Les champs username et mot de passe doivent être remplis")


