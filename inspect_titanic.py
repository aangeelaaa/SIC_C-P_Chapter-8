import pandas as pd

df = pd.read_csv("data/Titanic-Dataset.csv")
print(df.shape)
print(df.dtypes)
print(df.isna().sum().sort_values(ascending=False).head(10))
print(df.head(3).to_dict(orient="records"))