def stop_at_zero(n):
    print(n)
    if n == 0:
        return 0
    return stop_at_zero(n-1)
print(stop_at_zero(15))