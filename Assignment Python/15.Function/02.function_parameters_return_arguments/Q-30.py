def order_summary(item, quantity=1, price=100, delivery_fee=40):
    return quantity * price + delivery_fee

print(order_summary("Notebook"))
print(order_summary("Notebook", quantity=3, price=50))
print(order_summary("Notebook", delivery_fee=80))