def outer_function():
    message = "Hello from outer function"

    def inner_function():
        return message

    return inner_function


my_function = outer_function()
print(my_function())

# message remains available even after outer_function() has finished. This happens because inner_function remembers the variable from its outer function’s scope. This is called a closure.