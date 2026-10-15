def transform_sales(df):
    df = df.copy()

    df["total_amount"] = df["units_sold"] * df["unit_cost"]

    return df