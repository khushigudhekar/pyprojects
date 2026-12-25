# name=input("Enter your name:")
# print("Hello"+ name)
# age=20
# new_age=int(age)+1
# # print(new_age)

# b=int(input("Enter the value of a:"))
# a=int(input("Enter the value of b:"))
# sum=a+b
# print(sum)
name="Khushu is good girl"
# print(name.lower())
# String are immutable in py
# print(name.find("gi"))
# replace
# print(name.replace("Khushu","sonu"))
# check for presense in is keyword
# print('girl' in name)
# opereator precidance
# ans=(2+5)*6
# print(ans)
# print(5!=2)

# marks=88
# if marks >=80:
#     print("You got grade A")
# elif(marks<80 and marks>=60):
#     print("You got grade B")
# else:
#     print('C')
# i=5
# while i>=1:
#     print(i*"*")
#     i-=1

# for i in range(1,6):
#     print(i)

# num=int(input("Enter any no: "))
# if num%2==0:
#     print("Even")
# else:
#     print("odd")

# for i in range(2,11,2):
#     print(i)

marks=[98,99,79,'A',67]
print(marks)
# print(len(marks))
# print(marks[0])
# print(marks[-2])
# slicinfg a list
# lis[st:end]
# print(marks[-3:-2])
# for sc in marks:
    # print(sc)

# list are mutable
# marks.append(50)
# print(marks)
# marks.insert(1,50)
# print(marks)
# print(100 in marks)
# marks.clear()
# print(marks)
# tuples are immutable
# marks=(98,99,75,'A',67,75)
# print(type(marks))
# print(marks[2])
# print(marks.count(75))
# print(marks.index(75))
# set
# marks={98,99,75,'A',67,75}
# print(len(marks))
# for scope in marks:
#     print(scope)
# dictionary
# marks ={"Math":99,"Physics":99,"Cemestry":98}
# print(marks,type(marks))
def cal_gst(price):
    new_price=price+(price*0.18)
    print(new_price)

cal_gst(100)