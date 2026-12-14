from pathlib import Path
from load_data import load_csv
import numpy as np
import matplotlib.pyplot as plt


def count_rows(rows):
    return len(rows)


def total_sales(rows):
    total = 0.0
    for elem in rows:
        total += float(elem["Sales_Amount"])
    return round(total, 2)


def average_sales(rows):
    if len(rows) == 0:
        return 0.0
    return round(total_sales(rows) / len(rows), 2)


def sum_by_category(rows, column_name):
    totals = {}
    for elem in rows:
        key = elem[column_name]
        amount = float(elem["Sales_Amount"])
        totals[key] = totals.get(key, 0.0) + amount
    return totals


def sum_by_month(rows):
    totals = {}
    for elem in rows:
        month = elem["Sale_Date"][:7]
        amount = float(elem["Sales_Amount"])
        totals[month] = totals.get(month, 0.0) + amount
    return totals


def find_max_category(totals):
    best_name = ""
    best_value = -1.0
    for name, value in totals.items():
        if value > best_value:
            best_value = value
            best_name = name
    return best_name, round(best_value, 2)


def calculate_average_profit(rows):
    if len(rows) == 0:
        return 0.0
    profit_sum = 0.0
    for elem in rows:
        price = float(elem["Unit_Price"])
        cost = float(elem["Unit_Cost"])
        qty = int(elem["Quantity_Sold"])
        profit = (price - cost) * qty
        profit_sum += profit
    return round(profit_sum / len(rows), 2)



rows = load_csv("data/source.csv")

rows_count = count_rows(rows)
all_sales = total_sales(rows)
avg_sale = average_sales(rows)

by_category = sum_by_category(rows, "Product_Category")
top_category, top_category_sum = find_max_category(by_category)

by_month = sum_by_month(rows)
top_month, top_month_sum = find_max_category(by_month)

by_region = sum_by_category(rows, "Region")
north_sales = round(by_region.get("North", 0.0), 2)
south_sales = round(by_region.get("South", 0.0), 2)

avg_profit = calculate_average_profit(rows)


answers_lines = [
    f"Строк в файле: {rows_count}",
    f"Общая сумма продаж: {all_sales}",
    f"Средняя сумма продажи: {avg_sale}",
    f"Самая доходная категория: {top_category} ({top_category_sum})",
    f"Месяц с максимальными продажами: {top_month} ({top_month_sum})",
    "Продажи по месяцам:"
]

for m in sorted(by_month.keys()):
    answers_lines.append(f"  {m}: {round(by_month[m], 2)}")

answers_lines.append(f"Продажи в регионе North: {north_sales}")
answers_lines.append(f"Продажи в регионе South: {south_sales}")
answers_lines.append(f"Средняя расчётная прибыль на сделку: {avg_profit}")

answers_text = "\n".join(answers_lines)
print(answers_text)

results_dir = Path("results")
results_dir.mkdir(exist_ok=True)
with open("results/answers.txt", "w", encoding="utf-8") as outcome:
    outcome.write(answers_text + "\n")

sales_list = []
table_list = []
for elem in rows:
    sales_list.append(float(elem["Sales_Amount"]))
    table_list.append([float(elem["Unit_Price"]), int(elem["Quantity_Sold"])])

values = np.array(sales_list)
print("Форма values:", values.shape)
print("Среднее и максимум:", round(values.mean(), 2), round(values.max(), 2))

above_average = values[values > values.mean()]
print("Значений выше среднего:", len(above_average))

table = np.array(table_list)
print("Форма таблицы:", table.shape)
print("Первые три строки и два столбца:")
print(table[:3, :2])


charts = Path("charts")
charts.mkdir(exist_ok=True)

# График 1: линия по месяцам
months = sorted(by_month.keys())
month_values = []
for m in months:
    month_values.append(by_month[m])

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(months, month_values, marker="o")
ax.set_title("Продажи по месяцам")
ax.set_xlabel("Месяц")
ax.set_ylabel("Сумма продаж")
ax.grid(True)
plt.xticks(rotation=45)
fig.savefig(charts / "by_month.png", dpi=160, bbox_inches="tight")
plt.close()

# График 2: столбцы по категориям 
categories = list(by_category.keys())
category_values = list(by_category.values())

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(categories, category_values)
ax.set_ylim(bottom=0)
ax.set_title("Продажи по категориям")
ax.set_xlabel("Категория")
ax.set_ylabel("Сумма продаж")
fig.savefig(charts / "by_category.png", dpi=160, bbox_inches="tight")
plt.close()

# График 3: гистограмма распределения суммы продаж
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(values, bins=15)
ax.set_title("Распределение суммы продаж")
ax.set_xlabel("Сумма продажи")
ax.set_ylabel("Количество сделок")
ax.grid(axis="y")
fig.savefig(charts / "sales_hist.png", dpi=160, bbox_inches="tight")
plt.close()

# График 4: точки — себестоимость и цена
costs = []
prices = []
for elem in rows:
    costs.append(float(elem["Unit_Cost"]))
    prices.append(float(elem["Unit_Price"]))

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(costs, prices, alpha=0.6)
ax.set_title("Зависимость цены от себестоимости")
ax.set_xlabel("Себестоимость (Unit_Cost)")
ax.set_ylabel("Цена (Unit_Price)")
ax.grid(True)
fig.savefig(charts / "cost_vs_price.png", dpi=160, bbox_inches="tight")
plt.close()