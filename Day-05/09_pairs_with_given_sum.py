limit = int(input("Enter the limit: "))
target = int(input("Enter the required sum: "))

print("Pairs are:")

for first in range(1, limit + 1):
    for second in range(first + 1, limit + 1):
        if first + second == target:
            print(first, "and", second)
