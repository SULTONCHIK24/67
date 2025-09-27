#1
name=input("ismingizni kiriting: ")
print(name.upper())

#2
gap=input("gap kiriting: ")
print(len(gap))

#3
matn=input("matn kiriting: ")
print(matn[3:7:1],)
print(len(matn))

#4
text2=input("boshliq bilan matn kiriting: ")
print(text2.lstrip())


#5
text3=input("matn kiriting: ")
print(text3.split(" "))
print("".join(text3[::-1]))
