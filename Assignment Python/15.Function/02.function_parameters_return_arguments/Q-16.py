def format_name(first, last, uppercase=False):
    full_name = first + " " + last

    if uppercase:
        return full_name.upper()

    return full_name

print(format_name("Asha", "Sharma"))
print(format_name("Asha", "Sharma", True))