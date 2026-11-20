def calculate_stats(a, b, c):
    smallest = min(a, b, c)
    largest = max(a, b, c)
    total = a + b + c

    return smallest, largest, total

smallest, largest, total = calculate_stats(10, 4, 7)

print(smallest)
print(largest)
print(total)