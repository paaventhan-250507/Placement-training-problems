id = input()
name = input()
basic = int(input())
bonus = int(input())

employee = (id, name, basic, bonus)

total = employee[2] + employee[3]

print("Employee ID:", employee[0])
print("Employee Name:", employee[1])
print("Basic Salary:", employee[2])
print("Bonus:", employee[3])
print("Total Salary:", total)
