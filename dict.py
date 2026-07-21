# x={}
# print(x,type(x))
# # add --->refvar[key]=value
# x["roll no"]=101
# x["name"]="ram"
# print(x)

# # access ---->x[key]---->value
# print(x["name"])

# #  update--->ref[key]=newvalue
# x["name"]="sita"
# print(x["name"])



# stud = {
#     "rollno": 101,
#     "name": "ram",
#     "age": 30,
#     "sub": ["math", "eng"],
#     "marks":(90,89,67)
# }

# print(stud)

# # methods
# print(stud.keys())      
# print(stud.values())
# print(stud.items())

# # loop for keys
# for key in stud:
#     print(key)

# # loop for values
# for value in stud.values():
#     print(value)

# # loop for key-value pair
# for k, v in stud.items():
#     print(k, v)

# # subject list print
# for v in stud["sub"]:
#     print(v)


# for key in stud:
#     if key=="sub":
#         for v in stud[key]:
#             print(v)


# for k,v in stud.items()
#     print(k,v)
# sub:marks
# print(len(stud["sub"]))
# math--90
# for i in range(len(stud["sub"])):
#     print(stud["sub"][i], ":", stud["marks"][i])

# zip()
# for sv,mv in zip(stud["sub"],stud["marks"]):
#      print(sv,mv)


# stud={
#      101:{
#           "name":"ram",
#           "age":30,
#           "sub":["math,eng,java"],
#           "marks":(98,78,98)
#      },

#      102:{
#           "name":"sita",
#           "age":25,
#           "sub":["math,eng,java"],
#           "marks":(90,78,98)
#      },

#      103:{
#           "name":"shyam",
#           "age":27,
#           "sub":["math,eng,java"],
#           "marks":(98,78,80)
#      },
# }





# for key in stud:
#     for v in stud[key]["marks"]:
#         print(v,end=" ")
#     print()



# print(stud)
# print(stud[101])
# print(stud[101]["sub"])
# print(stud[101]["sub"[2]])


# for key in stud.values():
#     for key in value


# students = [
#     [101, "Ram", 80, 75, 90],
#     [102, "Sita", 95, 88, 92],
#     [103, "Gita", 70, 85, 78]
# ]

# ch = input("New Student Add? (yes/no): ")

# if ch == "yes":
#     id = int(input("Enter ID: "))
#     name = input("Enter Name: ")
#     m1 = int(input("Enter java Marks: "))
#     m2 = int(input("Enter python Marks: "))
#     m3 = int(input("Enter data Marks: "))

#     students.append([id, name, m1, m2, m3])

# print("\nStudent Details")

# topper_name = ""
# topper_per = 0

# for s in students:
#     per = (s[2] + s[3] + s[4]) / 3

#     print(s[1], "--->", per, "%")

#     if per > topper_per:
#         topper_per = per
#         topper_name = s[1]

# print("\nOverall Topper =", topper_name)
# print("Percentage =", topper_per)



# for id, data in students.items():
#     print(f"{id} ---> Java {data['java']}")



# students = {
#     101: {
#         "name": "Ram",
#         "java": 78
        
#     },
#     102: {
#         "name": "Sita",
#         "java": 90
#     }
# }

# for id, data in students.items():
#     print(f"{id} ---> Java {data['java']}")



# students = {
#     101: {
#         "name": "Ram",
#         "marathi": 80,
#         "english": 75,
#         "maths": 90
#     },
#     102: {
#         "name": "Sita",
#         "marathi": 95,
#         "english": 88,
#         "maths": 92
#     },
#     103: {
#         "name": "Gita",
#         "marathi": 70,
#         "english": 85,
#         "maths": 78
#     }
# }


