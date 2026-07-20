import pandas as pd
import plotly.express as px
import pydeck as pdk
import folium

from streamlit_folium import st_folium
import streamlit as st

from folium.plugins import MarkerCluster

from src.data import load_madrid


st.set_page_config(
    page_title="Madrid",
    page_icon="🏠",
    layout="wide",
)


st.title("🏠 Explorador de alojamientos Madrid")


df = load_madrid()


if df is None:
    st.stop()


# ------------------------
# Filtros
# ------------------------

st.sidebar.header(
    "Filtros Madrid"
)


neighbourhood_filter = st.sidebar.multiselect(
    "Barrio",
    options=sorted(
        df["neighbourhood"]
        .dropna()
        .unique()
    ),
)


room_filter = st.sidebar.multiselect(
    "Tipo de habitación",
    options=sorted(
        df["room_type"]
        .dropna()
        .unique()
    ),
)


price_min = float(
    df["price"]
    .dropna()
    .min()
)


price_max = float(
    df["price"]
    .dropna()
    .max()
)


price_filter = st.sidebar.slider(
    "Precio",
    min_value=price_min,
    max_value=price_max,
    value=(
        price_min,
        price_max,
    ),
)


availability_filter = st.sidebar.slider(
    "Disponibilidad anual",
    min_value=int(
        df["availability_365"]
        .min()
    ),
    max_value=int(
        df["availability_365"]
        .max()
    ),
    value=(
        int(
            df["availability_365"]
            .min()
        ),
        int(
            df["availability_365"]
            .max()
        ),
    ),
)



# ------------------------
# Filtrado único
# ------------------------

filtered_df = df.copy()


if neighbourhood_filter:
    filtered_df = filtered_df[
        filtered_df["neighbourhood"]
        .isin(neighbourhood_filter)
    ]


if room_filter:
    filtered_df = filtered_df[
        filtered_df["room_type"]
        .isin(room_filter)
    ]


filtered_df = filtered_df[
    filtered_df["price"]
    .between(
        price_filter[0],
        price_filter[1],
    )
]


filtered_df = filtered_df[
    filtered_df["availability_365"]
    .between(
        availability_filter[0],
        availability_filter[1],
    )
]


# eliminamos coordenadas inválidas
filtered_df = filtered_df.dropna(
    subset=[
        "latitude",
        "longitude",
    ]
)



st.metric(
    "Alojamientos filtrados",
    len(filtered_df),
)



# ------------------------
# st.map
# ------------------------

st.subheader(
    "Distribución rápida"
)


map_df = filtered_df[
    [
        "latitude",
        "longitude",
    ]
]


st.map(
    map_df,
    latitude="latitude",
    longitude="longitude",
)



# ------------------------
# PyDeck HexagonLayer
# ------------------------

st.subheader(
    "Densidad geográfica"
)


if not filtered_df.empty:

    layer = pdk.Layer(
        "HexagonLayer",
        data=filtered_df,
        get_position=[
            "longitude",
            "latitude",
        ],
        radius=150,
        elevation_scale=4,
        elevation_range=[
            0,
            1000,
        ],
        extruded=True,
    )


    view_state = pdk.ViewState(
        latitude=40.4168,
        longitude=-3.7038,
        zoom=11,
        pitch=40,
    )


    deck = pdk.Deck(
        layers=[layer],
        initial_view_state=view_state,
    )


    st.pydeck_chart(deck)



# ------------------------
# Folium MarkerCluster
# ------------------------

st.subheader(
    "Detalle geográfico"
)


marker_df = filtered_df


if len(marker_df) > 3000:

    marker_df = marker_df.sample(
        3000,
        random_state=42,
    )


m = folium.Map(
    location=[
        40.4168,
        -3.7038,
    ],
    zoom_start=11,
)


cluster = MarkerCluster()


for _, row in marker_df.iterrows():

    popup = f"""
    Barrio: {row['neighbourhood']}<br>
    Tipo: {row['room_type']}<br>
    Precio: {row['price']}
    """

    folium.Marker(
        location=[
            row["latitude"],
            row["longitude"],
        ],
        popup=popup,
    ).add_to(cluster)



cluster.add_to(m)


st_folium(
    m,
    width=900,
    height=600,
)



# ------------------------
# Plotly precio-disponibilidad
# ------------------------

st.subheader(
    "Precio frente a disponibilidad"
)


scatter_df = filtered_df[
    [
        "price",
        "availability_365",
        "room_type",
    ]
]


fig = px.scatter(
    scatter_df,
    x="availability_365",
    y="price",
    color="room_type",
    labels={
        "availability_365":
            "Disponibilidad (días)",
        "price":
            "Precio",
    },
)


st.plotly_chart(
    fig,
    use_container_width=True,
)



# ------------------------
# Evolución precio medio
# ------------------------

st.subheader(
    "Precio medio por disponibilidad"
)


line_df = (
    filtered_df
    .groupby(
        "availability_365"
    )["price"]
    .mean()
    .sort_index()
)


st.line_chart(
    line_df
)