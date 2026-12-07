def message(n):
    if n<10:
        return n
    
    remaining_digit=n//10
    return message(remaining_digit)
print(message(654))