sum=0
def message(n):
    global sum
    if n==0:
        return
    if n%2!=0:
        sum+=n
    return message(n-1)
    
message(6)
print(sum)