import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns
import os
from dotenv import load_dotenv
st.title("⚠️ Analyse des Risques")
load_dotenv()
# connexion PostgreSQL
engine = create_engine(os.getenv("DATABASE_URL"))

# requête SQL
query = """

SELECT

c.id_client,
t.montant,
t.statut,
a.nom_agence,
s.nom_segments,
p.nom_produit,
te.annee

FROM transactions t

JOIN comptes co USING(id_compte)
JOIN clients c USING(id_client)
JOIN agences a USING(id_agence)
JOIN segments s USING(id_segment)
JOIN produits p USING(id_produit)
JOIN temps te USING(id_temps)

"""

df = pd.read_sql(query, engine)

# créer score risque simple
df["score_risque"] = df["statut"].apply(
    lambda x: 1 if x == "Rejete" else 0
)

# sidebar filtres
st.sidebar.header("Filtres")

agence = st.sidebar.multiselect(
    "Agence",
    df["nom_agence"].unique()
)

segment = st.sidebar.multiselect(
    "Segment",
    df["nom_segments"].unique()
)

produit = st.sidebar.multiselect(
    "Produit",
    df["nom_produit"].unique()
)

annee = st.sidebar.slider(
    "Année",
    int(df["annee"].min()),
    int(df["annee"].max()),
    (2022, 2024)
)

# filtrage
if agence:
    df = df[df["nom_agence"].isin(agence)]

if segment:
    df = df[df["nom_segments"].isin(segment)]

if produit:
    df = df[df["nom_produit"].isin(produit)]

df = df[
    (df["annee"] >= annee[0]) &
    (df["annee"] <= annee[1])
]

# heatmap
st.subheader(" Corrélation")

corr = df[["montant", "score_risque"]].corr()

fig, ax = plt.subplots()
sns.heatmap(corr, annot=True, ax=ax)
st.pyplot(fig)

# scatter
st.subheader(" Montant vs Risque")

fig2, ax2 = plt.subplots()
ax2.scatter(df["score_risque"], df["montant"])
st.pyplot(fig2)

# top clients à risque
st.subheader(" Top 10 clients à risque")

risk_df = df.groupby("id_client")["score_risque"].mean().reset_index()

risk_df = risk_df.sort_values(
    "score_risque",
    ascending=False
).head(10)

def color(val):
    return "color:red" if val > 0 else "color:green"

st.dataframe(
    risk_df.style.map(color, subset=["score_risque"])
)

# bar chart
st.subheader(" Nombre transactions rejetées")

st.bar_chart(df["score_risque"].value_counts())