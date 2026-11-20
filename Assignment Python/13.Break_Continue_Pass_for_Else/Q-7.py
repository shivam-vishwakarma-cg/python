sentence=input("Enter sentence : ")
word=sentence.split()
target=input("Enter target word : ")
for i in word:
    
    if word==target:
        print("found")
        break
else:
    print("Not founded")