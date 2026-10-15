
import pandas as pd


def validate_sales(df):
    df = df.copy()
    original_df = df.copy()

    required_columns = [
        "sale_ref",
        "item_title",
        "units_sold",
        "unit_cost",
        "sale_date",
        "buyer_ref"
    ]

    # Проверяем, что все нужные колонки есть в файле
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Отсутствует обязательная колонка: {column}")

    # Приводим данные к нужным типам
    df["sale_ref"] = pd.to_numeric(df["sale_ref"], errors="coerce")
    df["buyer_ref"] = pd.to_numeric(df["buyer_ref"], errors="coerce")
    df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce")
    df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")
    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

    # Убираем лишние пробелы в названии товара
    df["item_title"] = df["item_title"].astype("string").str.strip()

    # Проверяем пропущенные значения
    invalid_nulls = df[required_columns].isnull().any(axis=1)

    # Проверяем значения, которые должны быть положительными
    invalid_sale_ref = df["sale_ref"] <= 0
    invalid_buyer_ref = df["buyer_ref"] <= 0
    invalid_units = df["units_sold"] <= 0
    invalid_unit_cost = df["unit_cost"] <= 0

    # Проверяем, что ID и количество — целые числа
    invalid_integers = (
        (df["sale_ref"] % 1 != 0)
        | (df["buyer_ref"] % 1 != 0)
        | (df["units_sold"] % 1 != 0)
    )

    # Проверяем повторяющиеся ID продаж
    invalid_duplicates = df["sale_ref"].duplicated(keep=False)

    # Проверяем пустые названия товаров
    invalid_titles = df["item_title"] == ""

    # Объединяем все проверки
    invalid = (
        invalid_nulls
        | invalid_sale_ref
        | invalid_buyer_ref
        | invalid_units
        | invalid_unit_cost
        | invalid_integers
        | invalid_duplicates
        | invalid_titles
    )

    # Собираем причины отклонения строк
    reasons = pd.Series("", index=df.index)

    reasons[invalid_nulls] += "Есть пропущенные значения; "
    reasons[invalid_sale_ref] += "Некорректный ID продажи; "
    reasons[invalid_buyer_ref] += "Некорректный ID покупателя; "
    reasons[invalid_units] += "Количество должно быть положительным; "
    reasons[invalid_unit_cost] += "Цена должна быть положительной; "
    reasons[invalid_integers] += "ID или количество должны быть целыми числами; "
    reasons[invalid_duplicates] += "Повторяющийся ID продажи; "
    reasons[invalid_titles] += "Пустое название товара; "

    # Разделяем правильные и неправильные строки
    valid = df[~invalid].copy()
    rejected = original_df[invalid].copy()

    # Добавляем причину отклонения
    rejected["reject_reason"] = reasons[invalid]

    return valid, rejected
