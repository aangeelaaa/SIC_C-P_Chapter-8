import streamlit as st

from src.data import load_madrid, load_titanic


st.set_page_config(
    page_title="Streamlit Data Studio",
    page_icon="📊",
    layout="wide",
)


def init_filters():
    defaults = {
        "titanic_sex": [],
        "titanic_embarked": [],
        "madrid_neighbourhood": [],
        "madrid_room_type": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_filters():
    st.session_state.titanic_sex = []
    st.session_state.titanic_embarked = []
    st.session_state.madrid_neighbourhood = []
    st.session_state.madrid_room_type = []


def render_sidebar():
    init_filters()

    with st.sidebar:
        st.title("📊 Navegación")

        st.page_link(
            "app.py",
            label="Inicio",
            icon="🏠",
        )

        st.page_link(
            "pages/1_titanic.py",
            label="Titanic",
            icon="🚢",
        )

        st.page_link(
            "pages/2_madrid.py",
            label="Madrid",
            icon="🏠",
        )

        st.page_link(
            "pages/3_galeria.py",
            label="Galería",
            icon="🖼️",
        )

        st.divider()

        st.header("Filtros globales")

        titanic = load_titanic()

        if titanic is not None:
            st.multiselect(
                "Sexo",
                options=sorted(
                    titanic["Sex"]
                    .dropna()
                    .unique()
                    .tolist()
                ),
                key="titanic_sex",
            )

            st.multiselect(
                "Puerto de embarque",
                options=sorted(
                    titanic["Embarked"]
                    .dropna()
                    .unique()
                    .tolist()
                ),
                key="titanic_embarked",
            )

        madrid = load_madrid()

        if madrid is not None:
            st.multiselect(
                "Barrio",
                options=sorted(
                    madrid["neighbourhood"]
                    .dropna()
                    .unique()
                    .tolist()
                ),
                key="madrid_neighbourhood",
            )

            st.multiselect(
                "Tipo de alojamiento",
                options=sorted(
                    madrid["room_type"]
                    .dropna()
                    .unique()
                    .tolist()
                ),
                key="madrid_room_type",
            )

        st.divider()

        st.button(
            "Restablecer filtros",
            on_click=reset_filters,
            use_container_width=True,
        )


render_sidebar()


st.title("Streamlit Data Studio")

st.write(
    """
Aplicación multipágina para explorar:

- 🚢 Pasajeros del Titanic
- 🏠 Alojamientos de Madrid

Selecciona una sección desde el menú lateral.
"""
)