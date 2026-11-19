menu = ["Nasi Goreng", "Mie Ayam", "Soto"]
number_of_days = 3
sales = []

for day in range(number_of_days):
    daily_sales = []
    for item in menu:
        quantity = int(input(f"Day {day + 1}, {item}: "))
        daily_sales.append(quantity)
    sales.append(daily_sales)

print("\nTotal per day:")
for i in range(number_of_days):
    total = 0
    for j in range(len(menu)):
        total += sales[i][j]
    print(f"Day {i + 1}: {total}")

menu_totals = []

for j in range(len(menu)):
    total = 0
    for i in range(number_of_days):
        total += sales[i][j]
    menu_totals.append((menu[j], total))

print("\nTotal per menu:", menu_totals)

best_name = ""
best_total = 0

for name, total in menu_totals:
    if total > best_total:
        best_name = name
        best_total = total

print(f"Best seller: {best_name} ({best_total})")