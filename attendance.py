name = input("Enter student name: ")
reg_no = input("Enter register number: ")

total_days = int(input("Enter total working days: "))
present_days = int(input("Enter present days: "))

attendance = (present_days / total_days) * 100

print("\nStudent Name:", name)
print("Register Number:", reg_no)
print("Attendance Percentage:", attendance)

if attendance >= 90:
    print("Excellent Attendance")
elif attendance >= 75:
    print("Eligible for Examination")
else:
    print("Not Eligible for Examination")