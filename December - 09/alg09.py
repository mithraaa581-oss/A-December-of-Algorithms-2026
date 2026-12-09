n, x = map(int, input().split())
arr = list(map(int, input().split()))

start = 0
total = 0
minimum = n + 1

for end in range(n):
    total += arr[end]

    while total > x:
        minimum = min(minimum, end - start + 1)
        total -= arr[start]
        start += 1

if minimum == n + 1:
    print(0)
else:
    print(minimum)

