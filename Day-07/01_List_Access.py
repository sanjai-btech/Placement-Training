n = int(input())
a = [int(input()) for _ in range(n)]
i = int(input())

if 0 <= i < n:
    print(a[i])
else:
    print("NONE")
