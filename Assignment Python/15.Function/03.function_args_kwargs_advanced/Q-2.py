def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(key + ":", value)

print_profile(name="Ravi", age=21, city="Pune")