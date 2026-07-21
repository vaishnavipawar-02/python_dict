# x=[[10,20][11.2,13.2][20,40]]
# # print 13.2
# print[x]
# # print[x[1]]
# # print[x[1][1]]


# for i in x:
#     if type(i)==list:
#         for j in i:
#             print(j)
#         continue
#     print(i)


# student=[[101,"ram",98],
#          [102,"sita",88],
#          [103,"ramu",77],
#          [104,"gita",66]]
# for i in student:
#     print(f"{i[1]}--->{i[2]}")


# student = []

# for i in range(4):
#     roll = int(input("Enter id No: "))
#     name = input("Enter Name: ")
#     marks = int(input("Enter Marks: "))

#     student.append([id, name, marks])

# for i in student:
#     print(f"{i[1]} ---> {i[2]}")



# print("SMS\n.add\n2.view\n3.update\n4.delete\n5.topper\n6.exit\n");
# choice=int(input("enter ur choice\n"))
# match choice:
#     case 1:
#         ip=int(input("how many student data u enter\n"))
#         for i in range(ip):
#             id=int(input("enter ur id\n"))
#             name=input("enter name")
#             marks=int(input("enter marks"))
#             student.append([id,name,marks])



stud = [ 
    [101, "Ram", 98],
    [102, "Sita", 88],
    [103, "Ramu", 78],
    [104, "Gita", 99]
    ]

while True:
    print("\nSMS")
    print("1. Add")
    print("2. View")
    print("3. Update")
    print("4. Delete")
    print("5. Topper")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        # Add Student
        case 1:
            n = int(input("How many students do you want to add? "))

            for i in range(n):
                sid = int(input("Enter ID: "))
                name = input("Enter Name: ")
                marks = int(input("Enter Marks: "))

                stud.append([sid, name, marks])
                print(f"Student {i+1} added")

        # View Student
        case 2:
            print("\nID\tName\tMarks")
            for i in stud:
                print(i[0], "\t", i[1], "\t", i[2])

        # Update Student
        case 3:
            sid = int(input("Enter student ID: "))

            for i in stud:
                if sid == i[0]:

                    print("1. Update Marks")
                    print("2. Update Name")
                    print("3. Update All Details")
                    print("4. Exit")

                    ch = int(input("Enter your choice: "))

                    if ch == 1:
                        new_marks = int(input("Enter new marks: "))
                        i[2] = new_marks
                        print("Marks updated successfully!")

                    elif ch == 2:
                        new_name = input("Enter new name: ")
                        i[1] = new_name
                        print("Name updated successfully!")

                    elif ch == 3:
                        i[1] = input("Enter new name: ")
                        i[2] = int(input("Enter new marks: "))
                        print("Details updated successfully!")

                    break

        # Delete Student
        case 4:
            sid = int(input("Enter student ID to delete: "))

            for i in stud:
                if sid == i[0]:
                    stud.remove(i)
                    print("Student deleted successfully!")
                    break

        # Topper
        case 5:
            if len(stud) > 0:
                topper = stud[0]

                for i in stud:
                    if i[2] > topper[2]:
                        topper = i

                print("\nTopper Details")
                print("ID:", topper[0])
                print("Name:", topper[1])
                print("Marks:", topper[2])

            else:
                print("No student data available!")

        # Exit
        case 6:
            print("Thank You!")
            break

        case _:
            print("Invalid Choice!")
            
