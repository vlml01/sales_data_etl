from sqlalchemy import create_engine
from sqlalchemy import text


def load_sales(df):
    engine = create_engine(
        "postgresql+psycopg2://postgres:password@localhost:5433/sales_data_etl"
    )

    
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT sale_ref FROM sales")
        )

        existing_ids = [row[0] for row in result]

    
    new_sales = df[~df["sale_ref"].isin(existing_ids)].copy()

    
    if not new_sales.empty:
        new_sales.to_sql(
            name="sales",
            con=engine,
            if_exists="append",
            index=False
        )

    print("Новых записей загружено:", len(new_sales))
    print("Повторных записей пропущено:", len(df) - len(new_sales))

    engine.dispose()