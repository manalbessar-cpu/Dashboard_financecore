# 📊 Dashboard Gestion des Risques – FinanceCore SA

## 📌 Description du projet

Ce projet consiste à concevoir un **dashboard analytique interactif avec Streamlit** connecté à une base **PostgreSQL financecore_db** afin d'aider les décideurs de **FinanceCore SA** à suivre la performance financière et analyser les risques clients.

Le dashboard permet :

* Visualisation des indicateurs clés (KPIs)
* Analyse des transactions bancaires
* Suivi des performances par agence
* Analyse des segments clients
* Détection simple du risque basé sur les transactions rejetées
* Export des données filtrées

Ce projet s'inscrit dans une démarche **Data Warehouse + Business Intelligence**.

---

## 🗂 Structure du projet

```
dashboard_financecore/

│
├── app.py
├── .gitignore
│
├── pages/
│   ├── Vue_Executive.py
│   └── analyse_risque.py
│
└── README.md
```

---

## 🧱 Modélisation Data Warehouse utilisée

Le projet repose sur une modélisation analytique avec :

### ⭐ Schéma en étoile

Table de faits :

* transactions

Tables de dimensions :

* temps
* clients
* comptes
* agences
* produits
* segments

Cette structure permet d’optimiser les analyses décisionnelles.

---

## 🛠 Technologies utilisées

* Python
* Streamlit
* PostgreSQL
* SQLAlchemy
* Pandas
* Matplotlib
* Seaborn

---

## 🗄 Base de données utilisée

Nom :

```
financecore_db
```

Tables principales :

```
transactions
temps
clients
comptes
produits
segments
agences
```

---

## 📊 Fonctionnalités du Dashboard

### 📈 Page Vue Exécutive

Affiche :

* Volume total des transactions
* Chiffre d’affaires total
* Nombre de clients actifs
* Montant moyen des transactions
* Evolution mensuelle
* CA par agence
* Répartition des segments clients
* Export CSV

---

### ⚠️ Page Analyse des Risques

Affiche :

* Heatmap de corrélation
* Analyse montant vs transactions rejetées
* Top 10 clients à risque
* Nombre de transactions rejetées

Score risque calculé avec :

```
transactions rejetées
```

---







## ▶️ Lancer le dashboard

Dans le terminal :

```
streamlit run app.py
```

Puis ouvrir :

```
http://localhost:8501
```

---

## 📊 Exemple de KPIs calculés

Le dashboard calcule automatiquement :

* volume transactions
* chiffre d’affaires
* nombre clients actifs
* montant moyen
* taux transactions rejetées

---

## 🎯 Objectif du projet

Permettre aux décideurs FinanceCore SA de :

* suivre l’activité bancaire
* analyser les performances commerciales
* détecter les risques clients
* faciliter la prise de décision stratégique

---

## 👩‍💻 Auteur

Projet réalisé par :

**Manal Bessar**

Dans le cadre d’un projet **Data Engineering / Data Analytics / Business Intelligence**
