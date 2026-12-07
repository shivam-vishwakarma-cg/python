def message(n):
    if n<10:
        return n
    last_digit=n%10
    remaining_digit=n//10
    return last_digit*message(remaining_digit)
print(message(333))