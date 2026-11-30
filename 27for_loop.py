for x in range(5):
     print("hello!!")

sum = 0
for x in range(5):
    sum = sum + x
    # print(x)
print("sum = ",sum)

for x in range(10,21):
    if(x % 2 == 0):
     print(x)
     
for x in range(10,21):
    if(x % 2 != 0):
     print(x)

student_list = ["neha","amit","john","seema"]
print(student_list[3])
student_list[2] = "abc"
print(student_list)

for student in student_list:
    print(student)

employee_list = ["omkar","hacker_saksham","aayush","pratham"]
employee_list.append("chaitanya")
employee_list.remove("omkar")
print(employee_list)