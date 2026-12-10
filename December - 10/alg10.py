n, m = map(int, input().split())
order = list(map(int, input().split()))
friends = set(map(int, input().split()))

result = []
for pid in order:
    if pid in friends:
        result.append(pid)

print(*result)
