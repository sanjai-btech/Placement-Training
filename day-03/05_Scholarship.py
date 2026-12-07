mark = int(input())
income = int(input())

if mark >= 90 and income <= 200000:
    print("Full Scholarship")
elif mark >= 80 and income <= 400000:
    print("50% Scholarship")
elif mark >= 70 and income <= 600000:
    print("25% Scholarship")
else:
    print("Not Eligible")
