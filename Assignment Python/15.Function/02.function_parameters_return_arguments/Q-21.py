def analyze_number(number):
    if number < 0:
        absolute_value = -number
    else:
        absolute_value = number

    is_even_value = absolute_value % 2 == 0
    digit_count = len(str(absolute_value))

    return absolute_value, is_even_value, digit_count

absolute_value, even, digits = analyze_number(-246)

print(absolute_value)
print(even)
print(digits)