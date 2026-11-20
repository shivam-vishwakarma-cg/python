def bill(item, quantity=1, price=100):
    return quantity * price

print(bill("Notebook"))
print(bill("Pen", 3, 20))
print(bill(item="Bag", quantity=2, price=500))