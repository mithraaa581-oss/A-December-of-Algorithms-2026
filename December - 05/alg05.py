
n, t, d = map(int, input().split())
a = list(map(int, input().split()))

found = False

for j in range(d, n):
    for i in range(j - d + 1):
        if a[i] + a[j] == t:
            print(i, j)
            found = True
            break

    if found:
        break

if not found:
    print(-1, -1)
