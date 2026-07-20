import pandas as pd

from src.data import load_titanic, load_madrid, validate_columns


def test_titanic_required_columns():
    df = load_titanic()

    assert df is not None

    required = {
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
    }

    assert required <= set(df.columns)


def test_titanic_survived_values_are_valid():
    df = load_titanic()

    assert df is not None

    assert set(df["Survived"].dropna().unique()) <= {0, 1}


def test_madrid_coordinates_are_valid():

    df = load_madrid()

    assert df is not None

    assert df["latitude"].between(
        -90,
        90,
    ).all()

    assert df["longitude"].between(
        -180,
        180,
    ).all()

'''
def test_required_columns():
    df = load_titanic("data/titanic.csv")
    assert {"survived", "sex", "age"} <= set(df.columns)

def test_survival_rate_is_a_probability():
    rate = survival_rate(load_titanic("data/titanic.csv"))
    assert 0 <= rate <= 1

def test_madrid_coordinates_are_valid():
    df = load_madrid("data/madrid_listings.csv")
    assert df["latitude"].between(-90, 90).all()
    assert df["longitude"].between(-180, 180).all()
'''
