working_days = int(input())
present_days = int(input())
percentage = (present_days / working_days) * 100
print(f"Attendance Percentage: {percentage:.2f}%")
if percentage >= 95:
    print("Excellent Attendance")
elif percentage >= 85:
    print("Good Attendance")
elif percentage >= 75:
    print("Eligible for Examination")
else:
    print("Not Eligible")
