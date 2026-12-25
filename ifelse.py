"""a= int(input("Enter your age :"))
print("your age is",a)
if(a>18):
    print("you can drive:")
else:
    print("You can not drive:")    

num=int(input("Enter the number"))
if(num<0):
    print("Number is negative")
elif(num>0):
     print("Number is positive")   
elif(num==1000):
    print("number is special")     
else:
    print("number is positive")    

#nested if else
num=18
if(num<0):
    print("number is negaitive")
elif(num>0):  
    if(num<=10):
        print("Number is between 0-10")
    elif(num>10 and num<20):
       print("number is between 10-20") 
    else:
       print("number is greater than 20")
else:
    print("Number is zero")

#Exercise
import time
timestamp=time.strftime('%d-%m-%y %I:%M:%S')
print(timestamp)
timestamp=time.strftime('%I')
print(timestamp)
timestamp=time.strftime('%M')
print(timestamp)
timestamp=time.strftime('%S')
print(timestamp)

x=int(input("Enter the number"))
match x:
    case 0:
        print("number is zero")
    case 1:
        print("number is one")
    case 2:
        print("number is two")    
    case 80:
        print(x,"number is 80")
    case _:
        print(x)            

#for loop
name="Shivam"
for i in name:
    print(i)
    if(i== 'm'):
        print("This is something special")

colors=["red","green","blue","black","pink"]   
for color in colors:
    print(color)
    for i in color:
        print(i)     

 #range function in python
#start
for k in range(5):
    print(k)
#stop
for k in range(1,9):
    print(k)   
#step
for k in range(1,10,2):
    print(k)

#while loop in python
i=0
while(i<=3):
    print(i)
    i=i+1
print("done with the loop")

count=3
while(count >0):
    print(count)
    count=count-1

#break and continue
u=int(input("enter any number:"))
for i in range(12):
    if(i==10):
        break
    print(f"{u} x ",i+1,"=",u*(i+1))

u=int(input("enter any number:"))
for i in range(12):
    if(i==10):
        print("skip the iteration")    
        continue

    print(f"{u} x ",i+1,"=",u*(i+1))  

for i in [2,3,4,6,8,0]:
    if(i%2 !=0):
        continue
    print(i)
    #print("Thank you")
#continue
for i in range(1,101,1):
    print(i,end=' ')
    if(i==50):
        print("thank you")

def average(a=9,b=2):
    print("The average is",(a+b)/2)
average(b=9)

def name(fname,mname="khushi",lname="gudhekar"):
    print("hello",fname,mname,lname)
name("sonu","gajanan")    

def average(a,b,c=6):
    print("average",(a+b+c)/2)
average(a=4,b=10)   

def average(a,b,c=6):
    print("average",(a+b+c)/2)
average(4,10)   

#arbitary arguments
import numbers


def average(*numbers):
    sum=0
    for i in numbers:
        sum=sum+i
    print("Average of numbers",sum/len(numbers))    
average(5,6,7,8,9)

#keyword arbitary argument
def name(**numbers ):
    print("hello",numbers["fname"],numbers["mname"],numbers["lname"])
name(mname="gajanan",lname="gudhekar",fname="khushi")    

def show_details(*args, **kwargs):
    print("Positional args:", args)
    print("Keyword args:", kwargs)

show_details(1, 2, name="Alice", age=30)

def create_userinfo_profile(**kwargs):
    print("user info:")
    for key,value in kwargs.items():
        print(f"{ key}:{value}")
        
create_userinfo_profile(name="khushi",age=18,job="IT engineer",carname="BMW",color="White")

def show_info(**kwargs):
    print("keys:",kwargs.keys())
    print("values:",kwargs.values())
    print("Item",kwargs.items())

    if 'name' in kwargs:
        print("Hello",kwargs.get('name'))
    print("Total entries",len(kwargs))
show_info(name="alice",age=18,job="Engineer")      
"""
