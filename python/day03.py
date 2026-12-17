word =" PYT HON"
print(word[0:3])
print(len(word))
print(word[::-1])
print(word.lower())
print(word.strip())
print(word.replace(" HON","HON"))
print(word.count(" "))
print(word.find("PY"))
word="Its"+word[:]
print(word)
print("========================")
sub=["python","java","sql","maths"]
print(sub[::-1])
sub[1]="Java"
print(sub)
sub.append("adbms")
print(sub)
sub.remove("adbms")
print(sub)
print(len(sub))
if "python" in sub:
    print("FOUND")
else:
    print("Look Elsewhere")
    
for sub in sub:
    print(sub)
print("=======================")
num=[50, 20, 80, 10, 40]
num.sort(reverse=True)
print(num)

print("\n=======Exercise=======")
str=input("Enter your name: ").upper()
print(str)
str=input("Enter a String: ")
print(str[::-1])
print(len(str))
ls=[1,2,3,4,5]
for ls in ls:
    print(ls)
sub=["python","java","sql","maths"]
req=input("Enter a subject: ").lower()
if req in sub:
    print("FOUND")
else:
    print("NOT FOUND")
