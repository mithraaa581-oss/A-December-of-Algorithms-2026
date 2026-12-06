
n, m = map(int, input().split())

list1 = []
list2 = []

for i in range(n):
    x = int(input())
    if x >= 0:
        list1.append(x)

for i in range(m):
    x = int(input())
    if x >= 0:
        list2.append(x)

result = sorted(list1 + list2)

print(result)
