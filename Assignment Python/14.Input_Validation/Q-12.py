balance=2000
amount=float(input("Enter deposite amount :  "))

while True:
    if amount<=0:
        amount=float(input("Enter deposite amount :  "))
    else:
        balance+=amount
        break

print("balance : ",balance)

