#CONDITIONS AND LOOPS
marks=int(input("Enter Your Marks(0-100):"))

while marks<0 or marks>100:
    print("Invalid Marks")
    marks=int(input("Enter Your Marks(0-100):"))

if marks>=40:
    res="Pass"
else:
    res="Fail"
    gr="F"
    
if marks>=90:
    gr="A"
elif marks>=75:
    gr="B"
elif marks>=60:
    gr="C"
elif marks>=40:
    gr="D"

print(f"Marks: {marks} \nGrade: {gr}\nResult: {res}")

age = int(input("Enter Your Age:"))
student=bool(input("Are You a Student? (True/False): ").lower())

if age >= 18 and student:
    print("Eligible")

if age < 18 or student:
    print("One condition is true")

if not student:
    print("Condition is true")

total=0
for i in range(1,11):
    if i==9:
        break
    total+=i
    print(i)

print(total)


i = 1
while i <= 5:
    if i==3:
        i+=1
        continue
    print(i)
    i += 1