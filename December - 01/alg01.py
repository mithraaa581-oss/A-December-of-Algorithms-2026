num=int(input("Enter a number:"))
target=int(input("Enter a number:"))
arr=[int(x) for x in input()]
count=0
for i in range(num):
  for j in range(i+2,num):
    if arr[i]+arr[j]==target:
      count=count+1
print(count)
