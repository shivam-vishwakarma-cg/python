def multiply_all(*args):
    product = 1

    for number in args:
        product *= number

    return product

print(multiply_all(2, 3, 4))
print(multiply_all())