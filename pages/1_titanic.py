import altair as alt
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

from src.data import load_titanic


st.set_page_config(
    page_title="Titanic",
    page_icon="🚢",
    layout="wide",
)


st.title("🚢 Explorador Titanic")


df = load_titanic()

if df is None:
    st.stop()


# -----------------------
# Filtros
# -----------------------

st.sidebar.header("Filtros Titanic")


sex_filter = st.sidebar.multiselect(
    "Sexo",
    options=sorted(df["Sex"].dropna().unique()),
)


class_filter = st.sidebar.multiselect(
    "Clase",
    options=sorted(df["Pclass"].dropna().unique()),
)


age_min = float(
    df["Age"].min()
)

age_max = float(
    df["Age"].max()
)


age_filter = st.sidebar.slider(
    "Rango de edad",
    min_value=age_min,
    max_value=age_max,
    value=(age_min, age_max),
)


embarked_filter = st.sidebar.multiselect(
    "Puerto de embarque",
    options=sorted(
        df["Embarked"]
        .dropna()
        .unique()
    ),
)


# -----------------------
# Filtrado único
# -----------------------

filtered_df = df.copy()


if sex_filter:
    filtered_df = filtered_df[
        filtered_df["Sex"].isin(sex_filter)
    ]


if class_filter:
    filtered_df = filtered_df[
        filtered_df["Pclass"].isin(class_filter)
    ]


filtered_df = filtered_df[
    filtered_df["Age"].between(
        age_filter[0],
        age_filter[1],
    )
]


if embarked_filter:
    filtered_df = filtered_df[
        filtered_df["Embarked"].isin(
            embarked_filter
        )
    ]


# -----------------------
# KPIs
# -----------------------

col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Pasajeros",
        len(filtered_df),
    )


with col2:
    survival = (
        filtered_df["Survived"]
        .mean()
        if len(filtered_df)
        else 0
    )

    st.metric(
        "Supervivencia",
        f"{survival:.1%}",
    )


with col3:
    st.metric(
        "Edad mediana",
        f"{filtered_df['Age'].median():.1f}"
        if len(filtered_df)
        else "N/D",
    )


with col4:
    st.metric(
        "Tarifa mediana",
        f"{filtered_df['Fare'].median():.2f}"
        if len(filtered_df)
        else "N/D",
    )


st.divider()


# -----------------------
# 1. Barras supervivencia
# -----------------------

st.subheader(
    "Supervivencia por sexo y clase"
)


survival_group = (
    filtered_df
    .groupby(
        ["Sex", "Pclass"]
    )["Survived"]
    .mean()
    .reset_index()
)


if not survival_group.empty:

    chart_data = survival_group.pivot(
        index="Sex",
        columns="Pclass",
        values="Survived",
    )

    st.bar_chart(chart_data)



# -----------------------
# 2. Heatmap correlaciones
# -----------------------

st.subheader(
    "Correlaciones numéricas"
)


numeric_df = filtered_df.select_dtypes(
    include="number"
)


if not numeric_df.empty:

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax,
    )

    st.pyplot(fig)



# -----------------------
# 3. Altair edad
# -----------------------

st.subheader(
    "Edad y supervivencia"
)


alt_chart = (
    alt.Chart(filtered_df)
    .mark_circle(size=70)
    .encode(
        x="Age",
        y="Fare",
        color=alt.Color(
            "Survived:N",
            title="Supervivió",
        ),
        tooltip=[
            "Name",
            "Age",
            "Fare",
            "Sex",
            "Pclass",
            "Survived",
        ],
    )
    .add_params(
        alt.selection_point()
    )
    .interactive()
)


st.altair_chart(
    alt_chart,
    use_container_width=True,
)



# -----------------------
# 4. Vega-Lite composición
# -----------------------

st.subheader(
    "Composición por clase"
)


vega_class = {
    "mark": {
        "type": "arc",
    },
    "encoding": {
        "theta": {
            "field": "count",
            "type": "quantitative",
        },
        "color": {
            "field": "Pclass",
            "type": "nominal",
        },
        "tooltip": [
            {
                "field": "Pclass",
                "type": "nominal",
            },
            {
                "field": "count",
                "type": "quantitative",
            },
        ],
    },
    "data": {
        "values": (
            filtered_df
            .groupby("Pclass")
            .size()
            .reset_index(
                name="count"
            )
            .to_dict(
                orient="records"
            )
        )
    },
}


st.vega_lite_chart(
    vega_class,
    use_container_width=True,
)



# -----------------------
# 5. Plotly facet
# -----------------------

st.subheader(
    "Vista facetada por clase y sexo"
)


if not filtered_df.empty:

    fig = px.histogram(
        filtered_df,
        x="Age",
        color="Survived",
        facet_col="Pclass",
        facet_row="Sex",
        nbins=20,
        title="Distribución de edad",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )



# -----------------------
# Ausentes
# -----------------------

st.subheader(
    "Valores ausentes"
)


missing = (
    filtered_df
    .isna()
    .sum()
    .sort_values(
        ascending=False
    )
)


st.dataframe(
    missing.to_frame(
        "Valores ausentes"
    )
)