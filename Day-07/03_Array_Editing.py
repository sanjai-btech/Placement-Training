n = int(input())
a = list(map(int, input().split()))
i, x = map(int, input().split())

if 0 <= i < n:
    a[i] = x

print(*a)
