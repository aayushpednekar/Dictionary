student_dict = {
    "roll no" : 7,
    "name ": "pratham",
    "year" : "3rd year",
    "makrs" : 70
}
print(student_dict)
roll = student_dict["roll no"]
print("Roll no =", roll)
roll_get = student_dict.get("roll no")
print("by using get roll no =",roll_get)

# adding key value pair
student_dict["school"] = "saraswati"
print(student_dict)

# getting all key values
allkeys = student_dict.keys()
print(allkeys)

# getting all values
allvalues = student_dict.values()
print(allvalues)

for student_key in student_dict.keys():
    print(student_key)