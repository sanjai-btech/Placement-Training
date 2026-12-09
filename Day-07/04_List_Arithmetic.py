n = int(input())
a = list(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))

print(*(a[i] + b[i] for i in range(min(n, m))))
