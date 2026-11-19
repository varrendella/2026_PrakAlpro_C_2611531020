LAST_DIGIT = 0
daily_limit = 30000 + (LAST_DIGIT * 1000)

expenses = []

for i in range (7):
    expense = int(input(f"day {i + 1}: "))
    expenses.append(expense)

total = 0
for x in expenses:
    total += x

average = total / 7

highest = expenses[0]
highest_day = 1

for i in range(7):
    if expenses[i] > highest:
        highest = expenses[i]
        highest_day = i + 1

days_above_limit = 0

for x in expenses:
    if x > daily_limit:
        days_above_limit += 1

print("daily limit:", daily_limit)
print("total:", total)
print("average:", round(average, 1))
print("highest day:", highest_day)
print("days above limit:", days_above_limit)