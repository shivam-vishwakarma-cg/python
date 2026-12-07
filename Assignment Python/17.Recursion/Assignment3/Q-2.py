def message(n):
    if n==0:
        return
    if n%2==0:
        print("hello")
    return message(n-1)
message(6)