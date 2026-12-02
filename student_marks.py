print("===== STUDENT MARKS CALCULATOR =====")

name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
english = float(input("Enter English marks: "))
science = float(input("Enter Science marks: "))
hindi = float(input("Enter Hindi marks: "))
computer = float(input("Enter Computer marks: "))

total = maths + english + science + hindi + computer

percentage = total / 5

print("\n===== RESULT =====")
print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if maths >= 33 and english >= 33 and science >= 33 and hindi >= 33 and computer >= 33:
    print("Result: PASS")
else:
    print("Result: FAIL")
if percentage>=90:
    print("grade a")
else:
    print(" grade b")
