def compare(a, b):
    if a > b:
        message = "A is greater"
        difference = a - b
    elif b > a:
        message = "B is greater"
        difference = b - a
    else:
        message = "Equal"
        difference = 0

    return message, difference

result, difference = compare(10, 6)

print(result)
print(difference)