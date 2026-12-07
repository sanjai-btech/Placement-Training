salary = int(input())
leave_days = int(input())

if leave_days <= 2:
    deduction = 0
elif leave_days <= 5:
    deduction = (leave_days - 2) * 200
else:
    deduction = (3 * 200) + (leave_days - 5) * 500

print("Salary Deduction: Rs.", deduction)
print("Final Salary: Rs.", salary - deduction)
