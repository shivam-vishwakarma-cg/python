def calculate_pay(hours, rate=200, bonus=0):
    return hours * rate + bonus

print(calculate_pay(8))
print(calculate_pay(8, 250, 500))
print(calculate_pay(hours=8, bonus=600))