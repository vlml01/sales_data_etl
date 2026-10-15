def save_sales(valid, rejected):
    valid.to_csv(
        "data/processed/sales_processed.csv",
        index=False
    )

    rejected.to_csv(
        "data/rejected/sales_rejected.csv",
        index=False
    )