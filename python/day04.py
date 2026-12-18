student={
    "name":"Yash",
    "age":21,
    "course":"MCA",
    "marks":85
}
print(student)
print(student["name"])
student["city"]="pune"
student["marks"]=90
print(student)
del student["city"]
print(student)
if "name" in student:
    print(f"name:{student["name"]} exists")
if "marks" not in student:
    print(f"marks not available")
else:
    print(f"marks:{student["marks"]} available")
print(len(student))
for i in student:
    print(i,":",student[i])

print("====================================")
num = [10, 20, 10, 30, 20, 40]
print(f"List:{num}")
num={10,20,10,30,20,40}
print(f"Set:{num}")
myset=set()
print(myset)
myset.add("apple")
myset.add("mango")
myset.add("banana")
print(myset)
myset.remove("banana")
print(myset)
if "apple" in myset:
    print("apple is available")
print(len(myset))
for i in myset:
    print(i)
    
print("\n==========Exercise===========")
stu={
    "name":"Yash",
    "age":21,
    "course":"MCA",
    "marks":100
}
for i in stu:
    print(i,":",stu[i])

stu["marks"]=95
for i in stu:
    print(i,":",stu[i])

myset={10,20,10,30,40,20,50}
for i in myset:
    print(i)
print(len(myset))

pro={
    "apple":50,
    "banana":10,
    "mango":100
}
for i in pro:
    print(f"{i}:{pro[i]}")