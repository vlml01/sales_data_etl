from reader import read_sales
from validator import validate_sales
from transformer import transform_sales
from loader import load_sales
from saver import save_sales

# Читаем CSV
df = read_sales()

# Проверяем данные
valid, rejected = validate_sales(df)

# Преобразуем корректные данные
transformed = transform_sales(valid)

# Сохраняем обработанные и отклонённые данные
save_sales(transformed, rejected)

# Выводим результат
print(transformed.head())
print("Корректных строк:", len(transformed))
print("Отклонённых строк:", len(rejected))

# Загружаем данные в PostgreSQL
load_sales(transformed)

print("Данные загружены в PostgreSQL!")