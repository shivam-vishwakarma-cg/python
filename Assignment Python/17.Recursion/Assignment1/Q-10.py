def count_digit(digit,power):
    if power ==0:
        return 1
    return digit*count_digit(digit,power-1)
print(count_digit(2,3))
