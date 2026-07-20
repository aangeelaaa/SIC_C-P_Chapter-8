import time

import altair as alt
import graphviz
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns
import streamlit as st

from src.data import load_titanic, load_madrid


st.set_page_config(
    page_title="Galería",
    page_icon="🖼️",
    layout="wide",
)


st.title("🖼️ Galería de visualización")


titanic = load_titanic()
madrid = load_madrid()


if titanic is None or madrid is None:
    st.stop()



def show_render_time(start):
    elapsed = time.perf_counter() - start

    st.caption(
        f"Tiempo de render: {elapsed:.6f} segundos"
    )



def show_code(code):
    with st.expander(
        "Fragmento de código relevante"
    ):
        st.code(
            code,
            language="python",
        )



tabs = st.tabs(
    [
        "Nativos",
        "Matplotlib/Seaborn",
        "Altair",
        "Vega-Lite",
        "Plotly",
        "Mapas",
        "Arquitectura",
    ]
)



# ==================================================
# NATIVOS
# ==================================================

with tabs[0]:

    st.header("Componentes nativos Streamlit")

    st.write(
        """
Úsalo cuando:
necesites una exploración rápida sin añadir dependencias.

Limitación:
menos control visual que librerías especializadas.
"""
    )

    start = time.perf_counter()

    survival = (
        titanic
        .groupby("Pclass")["Survived"]
        .mean()
    )

    st.bar_chart(
        survival
    )

    show_render_time(start)

    show_code(
        """
survival = (
    df.groupby("Pclass")
      ["Survived"]
      .mean()
)

st.bar_chart(survival)
"""
    )



# ==================================================
# MATPLOTLIB / SEABORN
# ==================================================

with tabs[1]:

    st.header(
        "Matplotlib / Seaborn"
    )

    st.write(
        """
Úsalo cuando:
necesites gráficos estadísticos muy personalizados.

Limitación:
requiere gestionar figuras y puede ser menos interactivo.
"""
    )


    start = time.perf_counter()


    fig, ax = plt.subplots(
        figsize=(7, 4)
    )

    sns.boxplot(
        data=titanic,
        x="Pclass",
        y="Fare",
        ax=ax,
    )


    st.pyplot(fig)


    show_render_time(start)


    show_code(
        """
fig, ax = plt.subplots()

sns.boxplot(
    data=df,
    x="Pclass",
    y="Fare",
    ax=ax
)

st.pyplot(fig)
"""
    )



# ==================================================
# ALTAIR
# ==================================================

with tabs[2]:

    st.header(
        "Altair"
    )


    st.write(
        """
Úsalo cuando:
quieras gráficos declarativos interactivos.

Limitación:
puede quedarse corto con grandes volúmenes de datos.
"""
    )


    start = time.perf_counter()


    chart = (
        alt.Chart(
            titanic
        )
        .mark_circle()
        .encode(
            x="Age",
            y="Fare",
            color="Survived:N",
            tooltip=[
                "Name",
                "Age",
                "Fare",
            ],
        )
        .interactive()
    )


    st.altair_chart(
        chart,
        use_container_width=True,
    )


    show_render_time(start)


    show_code(
        """
chart = (
    alt.Chart(df)
    .mark_circle()
    .encode(
        x="Age",
        y="Fare",
        color="Survived:N"
    )
)

st.altair_chart(chart)
"""
    )



# ==================================================
# VEGA-LITE
# ==================================================

with tabs[3]:

    st.header(
        "Vega-Lite"
    )


    st.write(
        """
Úsalo cuando:
quieras describir visualizaciones mediante JSON.

Limitación:
menos cómodo para lógica compleja en Python.
"""
    )


    start = time.perf_counter()


    values = (
        titanic
        .groupby("Pclass")
        .size()
        .reset_index(
            name="count"
        )
        .to_dict(
            orient="records"
        )
    )


    spec = {
        "mark": "bar",
        "data": {
            "values": values
        },
        "encoding": {
            "x": {
                "field": "Pclass",
                "type": "nominal",
            },
            "y": {
                "field": "count",
                "type": "quantitative",
            },
        },
    }


    st.vega_lite_chart(
        spec,
        use_container_width=True,
    )


    show_render_time(start)


    show_code(
        """
spec = {
    "mark": "bar",
    "data": {"values": values},
    "encoding": {
        "x": {"field": "Pclass"},
        "y": {"field": "count"}
    }
}

st.vega_lite_chart(spec)
"""
    )



# ==================================================
# PLOTLY
# ==================================================

with tabs[4]:

    st.header(
        "Plotly"
    )


    st.write(
        """
Úsalo cuando:
necesites interacción avanzada y dashboards.

Limitación:
puede consumir más memoria en datasets grandes.
"""
    )


    start = time.perf_counter()


    fig = px.scatter(
        titanic,
        x="Age",
        y="Fare",
        color="Sex",
        hover_name="Name",
    )


    st.plotly_chart(
        fig,
        use_container_width=True,
    )


    show_render_time(start)


    show_code(
        """
fig = px.scatter(
    df,
    x="Age",
    y="Fare",
    color="Sex"
)

st.plotly_chart(fig)
"""
    )



# ==================================================
# MAPAS
# ==================================================

with tabs[5]:

    st.header(
        "Mapas"
    )


    st.write(
        """
Úsalo cuando:
quieras representar información espacial.

Limitación:
los mapas con muchos puntos necesitan agregación.
"""
    )


    start = time.perf_counter()


    map_data = madrid[
        [
            "latitude",
            "longitude",
        ]
    ].dropna()


    st.map(
        map_data
    )


    show_render_time(start)


    show_code(
        """
map_data = df[
    [
        "latitude",
        "longitude"
    ]
].dropna()

st.map(map_data)
"""
    )



# ==================================================
# ARQUITECTURA
# ==================================================

with tabs[6]:

    st.header(
        "Arquitectura de datos"
    )


    st.write(
        """
Flujo de la aplicación:

CSV → validación → cache → filtros → agregación → visualización
"""
    )


    start = time.perf_counter()


    graph = graphviz.Digraph()


    graph.edge(
        "CSV",
        "Validación",
    )

    graph.edge(
        "Validación",
        "Cache",
    )

    graph.edge(
        "Cache",
        "Filtros",
    )

    graph.edge(
        "Filtros",
        "Agregación",
    )

    graph.edge(
        "Agregación",
        "Visualización",
    )


    st.graphviz_chart(
        graph
    )


    show_render_time(start)


    show_code(
        """
graph = graphviz.Digraph()

graph.edge(
    "CSV",
    "Validación"
)

graph.edge(
    "Validación",
    "Cache"
)

graph.edge(
    "Cache",
    "Filtros"
)

graph.edge(
    "Filtros",
    "Agregación"
)

graph.edge(
    "Agregación",
    "Visualización"
)

st.graphviz_chart(graph)
"""
    )