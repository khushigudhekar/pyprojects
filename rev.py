# tony =input("What is your superhero name ")
# print(tony)
# old_age=input("enter your old age")

# new_age = int(old_age) + 2
# print(new_age)
# first=input("enter first number : ")
# second=input("enter second number : ")
# sum= int(first) + int(second)
# print("The sum is "+ str(sum))
# name="Khushi Gudhekar"
# print(name.replace("Khushi","kartik"))
# print(name)
# age =int(input("Enter your age"))
# if age >=18:
#     print("adult")
# elif age<=12:
#     print("small child")
# else:
#     print("minor")
# for i in range(5):
#     print(i)

# name="Khushi"
# for char in name:
#     print(char)

# def add(a,b):
#     return a+b

# result= add(5,6)
# print(result)


# def sub(c,d):
#     return c-d
# re=sub(8,7)
# print(re)
# name="Khushi"
# print(type(name))

# a=10
# b=20
# print(a <=b)

# age=20
# print(age> 18 and age <30)

# # or = at least one condn is true
# print(True or False)

# # not - one condn False then result is false
# print( not True )
# # Lists

# while Loop
# count=1
# while count <=5:
#     print(count)
#     count +=1

# num =1
# while num <=20:
#     print(num)
#     num +=2

# num =1
# while num <= 20:
#     if num %2 !=0:
#         print(num)
#     num +=1

# for i in range(10):
#     if i==5:
#         break
#     print(i)


# for i in range(10):
#     if i==8:
#         continue
#     print(i)


# message="""
# Hey Khushi you are the best hacker i meet thank for your support khushi mam

# """

# print(text[-3])
# print(text[0:3])
# print(text[2:5])
# print(text[:])
# step slicinng
#string[start:eend:step]
# print(text[0:6:2])
# print(text[::-1])

text="python programing"
# text="j"+text[1:]
# print(text)
# name="Hello"
# print(text + " "+ name)

# print("Pyhon "*3)
# print("Python" in text)
# print("Java" in text)
# print(text.upper())
# print(text.lower())

# print(text.capitalize())
# print(text.title())

# text="    Python  "
# print(text.strip())
# text ="I love Java"
# print(text.replace("Java","Python"))

# print(text.find("t"))
# print(text.count('p'))

# print(text.split(","))
word = "mom"

# if word== word[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# name="Khushi gudhekar"
# count=0
# for ch in name.lower():
#     if ch in "aeiou":
#         count+=1
# print(count)

# first=input("Enter your first name")
# last=input("Enter your last name")
# username= first.lower()+ "_" +last.lower()
# print(username)

fruits=["Apple","Mango","Papaya","Banana"]
# num=[12,35,56,76]
# mix=["apple",12,True,8.9]
# print(fruits[0])
# print(fruits)
# print(fruits[-1])
# print(fruits[0:3])
# fruits[1]="cherry"
# print(fruits)
#List we can modify after creation
# fruits.append("gava")
# fruits.insert(4,"watermalen")
# l1=[1,2,3,4]
# l2=[5,6,7]
# l1.extend(l2)
# print(l1)
# fruits.remove("Banana")
# fruits.pop()
# del fruits[0]
# print(fruits)
# fruits.clear()
# print(fruits)
# for fruit in fruits:

#    print(fruit)

# for i in range(len(fruits)):
#    print(i,fruits[i])
# print(fruits)
# num=[1,7,8,3,4]
# print(num * 6)
# num.sort(reverse=True)
# print(num)
# num.reverse()
# a=[1,2,3]
# b=a
# print(b)
# b.append(4)
# b=a.copy()
# print(b)
# print(sorted(num))
# numbers=[1,2,3,4,5,4]
# unique=list(set(numbers))
# print(unique)

# print(numbers.count(4))
# tuple
# tuple=("apple","banana","pineapple","chary")
# a=(5,)
# print(type(a))

# data = (10,20,30)

# a,b,c=data
# print(a)
# print(b)
# print(c)

# d=(12,3,4,5,5,8)
# a,*b,c,d=d
# print(a)
# print(b)
# print(c)
# print(d)

fruits={"apple","banana","pineapple","chary"}
# print(type(fruits))

num={1,20,3,4,50,5,}
n={90,40,60,}
# print(num)
# s=set()
# print(type(s))
# num.update([8,9,10])
# num.discard(1)
# for fruit in fruits:
#     print(fruit)
# print(num)
# print( 5 in num)
# print(num.union(n)) conbine all unique items
# print(num.intersection(n)) combine all common itens
# print(num.difference(n)) only in itemset A no in b (a-b)
# print(num.symmetric_difference(n)) element present in one set
# print(num.issubset(n))
# print(n.isdisjoint(num))

# nums = [1, 2, 2, 3, 3, 4]

# unique = list(set(nums))

# print(unique)


# class_A = {"Rahul", "Amit", "Priya"}
# class_B = {"Priya", "Rohan", "Rahul"}

# common = class_A & class_B

# print(common)

student={
    "name":"Khushi",
    "age":19,
    "city":"Akola"
}
# print(student)


# person=dict(name="Khushi",age=19)
# print(person)
# print(student["age"])
# print(student.get("name"))
student["salary"]=500000
# print(student)
# student.pop("age")
# print(student)
# del student["name"]
# print(student)

# for key in student:
#     print(key)


# for value in student.values():
#     print(value)

# print(student.keys())

# student.update({
#     "friends":"gody",
#     "cat":"mou"
# })
# print(student)

# students={
#    "student1":{
#     "name":"payal",
#     "age":28,


# },
#    "Student2":{
#        "name":"piyu",
#        "age":23

# }
# }
# print(students)

# square={
#    x:x*x for x in range(1,6)
# }
# print(square)

# p={
#     "name":"Khhushi"

# }
# p["name"]="Kartik"
# print(p)



# def greet():
#     print("Good morning mam")
# greet()

# def square(number):
#     return number * number
# print(square(2))
# print(square(3))

# def function_name():
#     print("Hey bestie")

# function_name()

# def person(name):
#     print("Hello",name)

# person("Khuhshi")

# def  sum(a,b):
#     print(a+b)

# sum(10,30)

# def test():
#     x =10
#     print(x)
# test()

# def add(*args):
#     return sum(args)

# print(add(10,20))

# square = lambda x:x*x
# print(square(5))

# def factorial(n):
#     if n == 1:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(5))


# def count_vowels(text):
#     vowels = "aeiou"
#     count = 0

#     for char in text.lower():
#         if char in vowels:
#             count += 1

#     return count

# print(count_vowels("Programming"))



# def count_vowels(text):
#     vowels="aeiou"
#     count=0
#     for char in text.lower():
#         if char in vowels:
#            count +=1
#     return count
# print(count_vowels("Programing"))

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1 = Student("Khushi", 20)

    


# class Student:
#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print(self.name)

# s1 = Student("Khushi")
# s1.display()

