
a = int(input("first no:"))
b = int(input("second no:"))
if(a>b):
    print("a is grater")
else:
    print("b is grater")

# age criteria
age = int(input("enter your age:"))
age_criteria = 18
if(age> age_criteria):
    print("allowed to vote")
else:
    print("not allowed")


# arithmetic operatation 
a = 10
b = 20
print("select Operation:")
print("1. add")
print("2. sub")
print("3. multiplication")
print("4. division")
operation = int(input("enter operation :"))
if operation == 1:
    print(a+b)
elif operation == 2:
    print(a-b)
elif operation == 3:
    print(a*b)
elif operation == 4:
    print(a/b)
else:
    print("Invalid Input")


# deposite condtion 
min_bal = 1500
bal = 2000
depo_amt = 15000

if depo_amt > min_bal:
    bal = bal + depo_amt
    print(bal)
else:
    print("invalid amt")


try:
    num = int(input("enter any number:"))
    result = 100/num
    print("result=", result)
except ZeroDivisionError:
    print("dont enter 0, it will give an error.")
except ValueError:
    print("enter numeric value only.")
except NameError:
    print("variable not declared.")
finally:
    print("in finally block")