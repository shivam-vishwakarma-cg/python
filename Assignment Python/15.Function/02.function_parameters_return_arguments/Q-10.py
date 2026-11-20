def get_min_max(a, b):
    if a < b:
        return a, b
    return b, a

smallest, largest = get_min_max(12, 5)
print(smallest)
print(largest)