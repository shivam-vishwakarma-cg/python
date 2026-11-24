#In a normal for loop, the loop variable is created in the current scope, so it remains available after the loop:
for number in range(3):
    pass

print(number)

# Output:
# 2

#But in Python 3, a list comprehension has its own temporary scope. Its loop variable does not overwrite a variable with the same name outside:

number = 100

squares = [number * number for number in range(3)]

print(squares)
print(number)

# Output:
# [0, 1, 4]
# 100

# So, for loops use the surrounding scope, while list comprehensions in Python 3 protect their internal loop variable.

#sir ai hai mereko nahi pata tha
