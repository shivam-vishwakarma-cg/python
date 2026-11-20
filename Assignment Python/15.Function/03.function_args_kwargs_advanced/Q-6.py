def calculate_discount(price, discount_percent):
    """
    Calculate the discounted price of an item.

    Parameters:
        price: The original price of the item.
        discount_percent: The discount percentage to subtract.

    Returns:
        The final price after applying the discount.
    """
    return price - (price * discount_percent / 100)

print(calculate_discount(1000, 10))