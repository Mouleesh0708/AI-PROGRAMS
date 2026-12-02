name=input("Enter student name")
n=int(input("Enter number of subjects"))
total=0
for i in range(1,n+1):
    mark=float(input("Enter mark for subject{i}:"))
    total+=mark
percentage=total/n
if percentage>=90:
    grade="A+"
    performance="Outstanding"
elif percentage>=80:
    grade="A"
    performance="Exellent"
elif percentage>=70:
    grade="B"
    performance="very good"
elif percentage>=60:
    grade="C"
    performance="good"
elif percentage>=50:
    grade="D"
    performance="average"
else:
    grade="F"
    performance="needs improvement"
print("\n-- academic performance--")
print("Student Name;",name)
print("total marks:",total)
print("Percentage:",round(percentage,2),"%")
print("Grade:",grade)
print("performance:",performance)