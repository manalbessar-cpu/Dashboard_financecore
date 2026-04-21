import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
st.set_page_config(page_title="Dashboard Finance", layout="wide")

st.title("📊 Vue Exécutive")

load_dotenv()
# connexion PostgreSQL
engine = create_engine(os.getenv("DATABASE_URL"))

# requête simple join tables
query = """

SELECT

t.montant,
t.type_operation,
te.annee,
te.mois,
c.id_client,
a.nom_agence,
s.nom_segments,
p.nom_produit

FROM transactions t

JOIN comptes co USING(id_compte)
JOIN clients c USING(id_client)
JOIN agences a USING(id_agence)
JOIN segments s USING(id_segment)
JOIN produits p USING(id_produit)
JOIN temps te USING(id_temps)

"""

df = pd.read_sql(query, engine)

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

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Volume Total",
    f"{df['montant'].sum():,.0f}"
)

col2.metric(
    "CA Total",
    f"{df[df['type_operation']=='Credit']['montant'].sum():,.0f}"
)

col3.metric(
    "Clients actifs",
    df["id_client"].nunique()
)

col4.metric(
    "Montant moyen",
    f"{df['montant'].mean():.2f}"
)

# evolution mensuelle
st.subheader("📈 Évolution mensuelle")

evolution = df.groupby(
    ["mois", "type_operation"]
)["montant"].sum().unstack()

st.line_chart(evolution)

# CA par agence
st.subheader("🏦 CA par agence")

st.bar_chart(
    df.groupby("nom_agence")["montant"].sum()
)

# segments
st.subheader("👥 Répartition segments")

st.bar_chart(
    df["nom_segments"].value_counts()
)

# export csv
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Télécharger CSV",
    csv,
    "data_filtre.csv",
    "text/csv"
)