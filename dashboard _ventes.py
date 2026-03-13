#L'importation des bibliotheques
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px
##Chargement des données

df=pd.read_csv("data_dashboard.csv")
print(df.head())


st.title("Dashboard des ventes")

##---------------------------Ajouter des filtres interactifs-----------
###Créer les filtres dans la sidebar
st.sidebar.header("Filtres")

# filtre région
region = st.sidebar.multiselect(
    "Choisir une région",
    options=df["region"].unique(),
    default=df["region"].unique()
)

# filtre catégorie
category = st.sidebar.multiselect(
    "Choisir une catégorie",
    options=df["category"].unique(),
    default=df["category"].unique()
)

# filtre année
year = st.sidebar.multiselect(
    "Choisir une année",
    options=df["annee"].unique(),
    default=df["annee"].unique()
)

###Appliquer les filtres au dataframe
df_filtered = df[
    (df["region"].isin(region)) &
    (df["category"].isin(category)) &
    (df["annee"].isin(year))
]



###---------------graphique filtrées-----
sales_region = df_filtered.groupby("region")["sales"].sum()

fig, ax = plt.subplots()
sales_region.plot(kind="bar", ax=ax, color="skyblue")

ax.set_title("Ventes par région")
ax.set_xlabel("Région")
ax.set_ylabel("Ventes")

st.pyplot(fig)

#Ajouter KPIs principaux : Total Sales, Total Profit, Average Profit Margin
total_sales = df["sales"].sum()
total_profit = df["profite"].sum()
avg_profit_margin = (df["profite"].sum() / df["sales"].sum()) * 100

st.title("Dashboard des ventes")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Avg Profit Margin", f"{avg_profit_margin:.2f}%")


#Ajouter des filtres interactifs

region = st.sidebar.selectbox(
    "Choisir une région",
    df["region"].unique()
)

category = st.sidebar.selectbox(
    "Choisir une catégorie",
    df["category"].unique()
)

filtered_df = df[(df["region"] == region) & (df["category"] == category)]

#---------------------Ajouter les graphiques interactifs----------------
#Ventes par catégorie
fig_sales = px.bar(
    filtered_df,
    x="category",
    y="sales",
    title="Sales par catégorie"
)

st.plotly_chart(fig_sales)


#Profit par région

fig_profit = px.bar(
    filtered_df,
    x="region",
    y="profite",
    title="Profit par région",
    color="region"
)

st.plotly_chart(fig_profit)


#Evolution des ventes dans le temps
fig_time = px.line(
    filtered_df,
    x="order_date",
    y="sales",
    title="Evolution des ventes"
)

st.plotly_chart(fig_time) 