count=0
def digit(n):
    global count
    if n==0:
        return 0
    if n==n:
        count+=1

    return digit(n-1)

digit(55)
print(count)