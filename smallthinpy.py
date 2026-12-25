# a=3
# b=3
# print(a is b) #exact Location of obj in memory
# print(a == b) #value 

# oop in py 
# parametrized constructor
# class Person:
#     def __init__(self,name,occ):
#         print("Hey i am a developer")
#         self.name=name
#         self.occ=occ
#     def info(self):
#         print(f"{self.name} is a {self.occ}")

# a=Person("Khushi","Developer")
# b=Person("Harry","HR")
# a.info()
# b.info()

# Decoraters in py

# def greet(fx):
#     def mfx():
#         print("good morning mam")
#         fx()
#         print("Thanks for using this function")
#     return mfx
# def greet(func):
#     def wrapper():
#         print("Before a function")
#         func()
#         print("after a function")
#     return wrapper
    
# @greet
# def good():
#     print("Hello Khushi")
# good()


# gettrs and setters in python


