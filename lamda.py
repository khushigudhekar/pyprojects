# double=lambda x:x*2
cube=lambda x:x*x*x
from functools import reduce
# avg=lambda x,y,z:(x+y+z)/3
# print(double(5))
# print(cube(5))
# print(avg(4,4,6))


# def app(fx,value):
#     return 6 +fx(value)

# print(app(lambda x:x*x,2))


# map fileter reduce
def cube(x):
    return x*x*x

# print(cube(2))
# newl=[]
num=[1,2,3,4,5,6]
# for item in l:
#     newl.append(cube(item))
# newl=list(map(cube,l))
# print(newl)


# def filter_funn(a):
#     return a>2

# newnl=list(filter(filter_funn,l))
# print(newnl)


# reduct
# def mysum(x,y):
#     return x+y
# sum= reduce(mysum,num)
# print(sum)

fruits=["Mango","Banana","Apple","Peru"]
for index,fruit in enumerate(fruits):
    '''Hello guys this is a fruits gatra'''
    print(index,fruit)
    if(index ==2):
        print("Khushis fevrate fruit")
        