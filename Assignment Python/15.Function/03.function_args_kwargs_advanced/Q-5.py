def show_person(name, age):
    print("Name:", name)
    print("Age:", age)

person = {"name": "Ravi", "age": 21}

show_person(**person)