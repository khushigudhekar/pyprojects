student={}
while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1.Add Student")
    print("2.View Student")
    print("3.Check Result")
    print("4.Exit")

    choice =input("Enter Your Choice: ")

    if choice =="1":
        name=input("Enter student Name: ")
        marks=int(input("Enter studet Marks: "))
        student[name]=marks
        print(f"{name}Successfully Added!")
  #view student
    elif choice =="2":
        if not student:
            print("No Student Found")
        else:
            for name,marks in student.items():
                print(name,":" ,marks)
  #check result
    elif choice =="3":
        name=input("Enter Student name: ")

        if name in student:
            marks =student[name]
            if marks >= 40:
                print("Pass")
            else :
                print("Fail")
        else:
            print("Student Not Found")


    #exit
    elif choice =="4":
        print("Existing...")
        break
    else:
        print("Invalid input")

