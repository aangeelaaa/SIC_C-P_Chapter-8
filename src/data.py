from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path("data")


TITANIC_COLUMNS = [
    "PassengerId",
    "Survived",
    "Pclass",
    "Name",
    "Sex",
    "Age",
    "SibSp",
    "Parch",
    "Ticket",
    "Fare",
    "Cabin",
    "Embarked",
]


MADRID_COLUMNS = [
    "id",
    "name",
    "host_id",
    "host_profile_id",
    "host_name",
    "neighbourhood_group",
    "neighbourhood",
    "latitude",
    "longitude",
    "room_type",
    "price",
    "minimum_nights",
    "number_of_reviews",
    "last_review",
    "reviews_per_month",
    "calculated_host_listings_count",
    "availability_365",
    "number_of_reviews_ltm",
    "license",
]


def validate_columns(
    df: pd.DataFrame,
    required_columns: list[str],
    dataset_name: str,
) -> bool:

    missing = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing:
        st.error(
            f"""
Error al cargar {dataset_name}.

Faltan columnas obligatorias:

{", ".join(missing)}
"""
        )

        return False

    return True


@st.cache_data
def load_titanic() -> pd.DataFrame | None:

    file_path = DATA_PATH / "Titanic-Dataset.csv"

    try:
        df = pd.read_csv(file_path)

    except FileNotFoundError:
        st.error(
            "No se encuentra data/Titanic-Dataset.csv"
        )
        return None

    if not validate_columns(
        df,
        TITANIC_COLUMNS,
        "Titanic",
    ):
        return None

    return df


@st.cache_data
def load_madrid() -> pd.DataFrame | None:

    file_path = DATA_PATH / "listings.csv"

    try:
        df = pd.read_csv(file_path)

    except FileNotFoundError:
        st.error(
            "No se encuentra data/listings.csv"
        )
        return None

    if not validate_columns(
        df,
        MADRID_COLUMNS,
        "Madrid",
    ):
        return None

    return df