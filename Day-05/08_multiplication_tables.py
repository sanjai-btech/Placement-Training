limit = int(input("How many tables do you want? "))
rows = int(input("How many lines in each table? "))

for table in range(1, limit + 1):
    print("\nTable of", table)

    for i in range(1, rows + 1):
        print(table, "x", i, "=", table * i)
