speed = int(input())

if speed <= 60:
    fine = 0
elif speed <= 80:
    fine = 500
elif speed <= 100:
    fine = 1000
else:
    fine = 2000

print("Traffic Fine: Rs.", fine)
