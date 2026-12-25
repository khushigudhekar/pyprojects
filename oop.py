# class Student:

#     # #default constructor
#     # def __init__(self):
    
#     #     print("Adding new student in database")
#     collage_name="JNV" #class attribute object attribute have a higher priority
#    #parametrized constructor
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
    
#     def welcome(self):
#         print("Welcome student",self.name)
    
#     def get_mark(self):
#         return self.marks
        
# print(Student.collage_name)

# s1=Student("Karan",98)
# print(s1.name,s1.marks)
# s1.welcome()
# print(s1.marks)



# class Car:
#     color="blue"
#     brand="mercedes"
# car1=Car()
# print(car1.brand)
# print(car1.color)


# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def get_avg(self):
#       sum =0
#       for val in self.marks:
#         sum += val
#       print("Hello",self.name,"your avg marks is : ",sum/3)

# s1 = Student("Tony andu",[98,89,90])
# s1.get_avg()

# s1.name="Khushi"
# s1.get_avg()

# class Student:
#     @staticmethod
#     def collage():
#         print("ABC collage")

# S1=Student()
# print(S1.collage())

# class Account:
#     def __init__(self,bal,acc):
#         self.balance=bal
#         self.account_no=acc

#     def debit(self,amount):
#         self.balance -= amount
#         print("Rs.",amount,"was debit",self.get_balance())
    
    
#     def credit(self,amount):
#         self.balance += amount
#         print("Rs.",amount,"was credit",self.get_balance())

#     def get_balance(self):
#         return self.balance

# acc1= Account(10000,12345)
# acc1.debit(100)
# acc1.credit(500)