def message(n):
    if n==0:
        return
    print("hello")
    return message(n-1)
message(4)