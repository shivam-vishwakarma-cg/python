arr=[1,2,34,-4,23,24]
for i in range(len(arr)):
    if arr[i]<0:
        continue
    if arr[i]%4==0 and arr[i]%6==0:
        print("divisible by both 4 and 6 : ",arr[i])
        break
else:
    print("no number divisible by both 4 and 6")
   