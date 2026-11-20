def make_message(name, /, *, greeting="Hello"):
    return greeting + ", " + name + "!"

# Valid calls
print(make_message("Ravi"))
print(make_message("Ravi", greeting="Namaste"))

# Invalid: name must be positional
try:
    make_message(name="Ravi")
except TypeError as error:
    print(error)

# Invalid: greeting must be a keyword argument
try:
    make_message("Ravi", "Hi")
except TypeError as error:
    print(error)