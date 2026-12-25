"""a=50
b=3
print("The value of",a,"+",b,"is :",a+b)
print("The value of",a,"-",b,"is :",a-b)
print("The value of",a,"*",b,"is :",a*b)
print("The value of",a,"/",b,"is :",a/b)
print("The value of",a,"**",b,"is :",a**b)

#explicit type casting in this type casting we force fully convert the values
a="1" 
b="2"
print(int(a)+int(b))
#implicit type casting in this type casting compiler convert the small value into big
a=3.15
b=2
print(a+b)
#user input
a=input("enter your name:")
print("hello ,good night "+a)
x=input("enter first number:")
y=input("enter second number:")
print("addition is",int(x)+int(y))
#string in python
name="harry"
#mutiline string 
k='''
hi khushi my name is kartik i am 
from Akola and my sister name is Aaradhya and sonu
0k
by
khushi
'''
print("multiline string is"+k)

name="harry"
print(name[0])
print(name[1])
print(name[-3])
print(name[3])
print(name[-4])
print(name[:])
fruit="mango"
print(len(fruit))
m=len(fruit)
print(m)
print(fruit[0:4])
print(fruit[1:4])
print(fruit[:4])
print(fruit[0:len(fruit)-3])
print(fruit[-1:len(fruit)-3])
print(fruit[-3:-1])
n="harry"
print(n[-4:-2])
"""
name="Harry is is good\n"
print(len(name))
print(name.upper())
print(name.lower())
print(name.rstrip('!'))
print(name.replace("harry","khushi"))
print(name.split())
print(name.capitalize())
print(name.center(50))
print(name.count("is"))
print(name.endswith("boy"))
print(name.find("it"))
#print(name.index("boy"))
n="Welcome"
print(n.isalpha())
print(name.islower())
print(name.isprintable())
p=" "
print(p.isspace())
print(n.istitle())
print(name.startswith("harry"))
print(n.swapcase())
print(n.istitle())
print(n.title())
