items = int(input())
capacity = int(input())

q = items // capacity
r = items % capacity

if r != 0:
    q += 1

print(q)
