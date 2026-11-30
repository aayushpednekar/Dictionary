# 1. create a student dictionary to store a student's details:
# 		Name: Rahul
# 		Age: 20
# 		Branch: Computer Engineering
		
# 	i) Display the complete dictionary.

std_dict = {
    "name": "abc",
    "age" : 20,
    "Branch": "Computer Engineering"
}
print(std_dict)


# 	ii) Write a program to display the student's age using the key Age.

def get_age(std_dict,age):
    Age = std_dict.get(age)
    print("age is ",Age)

get_age(std_dict,"age")


		
# 2. Create a dictionary named products with the following data:
# 		'Laptop': 50000,
# 		'Mouse': 500,
# 		'Keyboard': 1000


# 		i) display the price of Mouse.

product ={
    'laptop':50000,
    'mouse':500,
    'keyboard':1000
}
price = product.get('mouse')
print("price of mouse is ",price)

# 		ii) update price of keyboard to 1200

product['mouse'] = 1200
print(product)
		
# 3.Write a function calculate_grade() that accepts marks and returns:

# 	A for marks >= 90
# 	B for marks >= 75
# 	C for marks >= 50
# 	F for marks < 50

def calculate_grade(marks):
    if marks >=90:
        print("grade A")
    elif marks >=75:
        print("grade B")
    elif marks >=50:
        print(" grade C")
    else:
        print("F")

calculate_grade(89)


# 4. Write a function reverse_number() that accepts an integer and returns the reversed number.

def rev_no(num):
    rev = 0
    temp = num
    while num >0:
        digit = num %10
        rev = rev*10 + digit
        num = num //10
    print(rev)


rev_no(123)