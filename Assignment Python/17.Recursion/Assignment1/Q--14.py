def max_digit(n):
    if n < 10:
        return n
    last_digit = n % 10
    rest_max = max_digit(n // 10)
    if last_digit > rest_max:
        return last_digit
    return rest_max
print(max_digit(234))