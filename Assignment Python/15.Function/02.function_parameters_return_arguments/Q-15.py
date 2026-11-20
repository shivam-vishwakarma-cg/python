def create_email(username, domain="example.com"):
    return username + "@" + domain

print(create_email("asha"))
print(create_email("rahul", "gmail.com"))