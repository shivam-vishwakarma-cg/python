def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"

print(classify_number(5))
print(classify_number(-3))
print(classify_number(0))