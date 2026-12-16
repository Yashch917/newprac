#Variables, data types, input and operators

print('Hello')
name="Yash"
age=21
clg="MIT"
print(f"{name}({age}) from {clg}")
print(name+str(type(name)))
name=input("Enter new name:")
print("Hello "+name)
age=int(input("Enter your age:"))
print(f"{name} is {age+5} years old after 5 yrs")

print("---------------------------------------------------------------------------------")
print("User report")
name=input("Enter Your Name: ")
age=int(input("Enter Your Age: "))
Pym=int(input("Enter Your Python Marks: "))
Jym=int(input("Enter Your Java Marks: "))
Sym=int(input("Enter Your SQL Marks: "))
print("---------------------------------------------------------------------------------")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Total Marks: {Pym+Jym+Sym}")
print(f"Average Marks: {(Pym+Jym+Sym)/3}")