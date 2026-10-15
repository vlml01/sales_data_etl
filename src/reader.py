import pandas as pd


def read_sales():
    df = pd.read_csv("data/raw/sales_source.csv")
    return df