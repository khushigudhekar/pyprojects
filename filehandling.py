#Reading a file
#  f=open('main.txt','rb')
# print(f)
# text =f.read()
# print(text)
# f.close()

# writing in a file
# f=open('main.txt','w')
# f.write('Hello from code with harry')
# f.close()

# Append a file
# f=open('main.txt','a')
# f.write('Hello from Khushi')
# f.close()

# # with when you can use a with statement then no need to use a close ()
# with open('main.txt','w') as f:
#     f.write("open a file easily and no need to close it")


# f=open('main.txt','r')
# i=0
# i+=1
# while True:
#     line =f.readline()
#     print(line)
#     if not line:
#             break
#     m1=line.split(",")[0]
#     m2=line.split(",")[1]
#     m3=line.split(",")[2]
#     print(f"marks of students {i} in math is:{m1}")
#     print(f"marks of students {i} in english is:{m2}")
#     print(f"marks of students {i} in marathi is:{m3}")

# f=open('main.txt','w')
# lines=['line 1\n','line 2\n','line 3\n']
# f.writelines(lines)
# f.close()

with open('main.txt','r') as f:
    print(f)
    # Move to the 10th byte from the current position in a file
    f.seek(5) 
    # read the next five bites
    # print(f.tell())  tell method tells how no of seek will be apply
    data = f.read(5)
    print(data)



with open('main.txt','w') as f:
    f.write('Hello  Khushi')
    f.truncate(3)