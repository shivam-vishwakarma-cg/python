def count(n):
    if n == 0:
        return

    count(n + 1)
count(2)

# cause calling with 2 will never reach n==0 because Recursive case is (n+1) so this case never be == 0