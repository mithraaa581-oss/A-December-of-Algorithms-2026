
n = int(input())
arr = list(map(int, input().split()))

i = 0

while i < n - 1 and arr[i] < arr[i + 1]:
    i += 1

if i == 0 or i == n - 1:
    print("false")
else:
    while i < n - 1 and arr[i] > arr[i + 1]:
        i += 1

    if i == n - 1:
        print("false")
    else:
        while i < n - 1 and arr[i] < arr[i + 1]:
            i += 1

        if i == n - 1:
            print("true")
        else:
            print("false")
