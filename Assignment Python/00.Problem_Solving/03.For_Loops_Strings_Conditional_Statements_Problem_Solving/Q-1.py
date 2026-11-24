# Take a string containing letters, digits, spaces, and special characters.

# Using a for loop:

# Count uppercase letters.
# Count lowercase letters.
# Count digits.
# Count spaces.
# Count special characters.
# Print which category has the highest count.
# If two or more categories have the same highest count, print "Tie".

ul=0
ll=0
d=0
s=0
sp=0
a=input("enter a string")
for i in a:
    if i in "qwertyuiopasdfghjklzxcvbnm":
        ul+=1
    if i in "QWERTYUIOPASDFGHJKLZXCVBNM":
        ll+=1
    if i in "1234567890":
        d+=1
    if i in " ":
        s+=1
    if i in "!@#$%^&*()":
        sp+=1
print("uppercase: ",ul,"Lowercase",ll,"digit",d,"space",s,"speical character",sp)
if ul>ll>d>s>sp:
    print('UpperCase')
elif ll>d>s>sp>ul:
    print("LowerCase")
elif d>s>sp>ul>ll:
    print("Digit")
elif s>sp>ul>ll>d:
    print("Space")
else:
    print("Special character")
