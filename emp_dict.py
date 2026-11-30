emp_dict = {
    "emp_id": 101,
    "emp_name": "saksham",
    "emp_dept": "IT",
    "emp_salary" : 100000,
    "emp_exp": 10,
    "years of exp": 5
}
emp_dict["emp_joinDt"] = 2025
print(emp_dict)

dept = emp_dict["emp_dept"]
print("department = ", dept)

for allkeys in emp_dict.keys():
    print(allkeys)

for allvalues in emp_dict.values():
    print(allvalues)