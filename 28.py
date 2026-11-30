# find gretest no from 3 given nos
a = 10
b = 200
c = 80
if a > b and a > c:
    print("a is greater")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")

# print count of vowels
text = "hello world"
vowels = "aeiou"
ct = 0
for char in text.lower():
    if char in vowels:
        ct = ct + 1

print(ct)

# no divided by 5 in given list 
lst = [5,12,35,65,95,63,41,50]
no_5 =[]
for i in lst :
    if i%5 == 0:
        no_5.append(i)
print("no divided by 5 =",no_5)

# find unique no
lst = [10,20,15,30,10]
unique_lst = list(set(lst))
print(unique_lst)


# find leap year
year = [2016,2024,2012,2011,2014,2018]
j =[]
for i in year :
    if i%4 == 0 and i % 100 != 0: 
        j.append(i)
print(j)

# print triangle 
for row in range (1,6):
    for num in range(row):
        print(num,end = " ")
    print("\n")


# check if no is palindrome or not
num = 12
rev_num = 0
temp = num
while num >0:
    digit = num %10
    rev_num = rev_num*10 + digit
    num = num //10


print("rev no  =",rev_num)
if rev_num == temp :
    print("palindrome")
else:
    print("not palindrome")

# print sum of 1st 10 no
sum = 0
n = int(input("enter the number:"))
for i in range(n+1):
    sum = sum +i
print(sum)

# print largest no from lst
lst = [10,20,30,15,45,180,777]
largest = lst[0]
for num in lst:
    if num > largest:
        largest = num
print("largest no = ", largest)

# find smallest no 
lst =[1,10,20,30,777,0]
no =lst[0]
for num in lst:
    if num<no:
        no = num
print("smallest no =",no)

# print even no from lst
lst = [2,13,14,15,16,20,30]
for even in lst:
    if even % 2 ==0:
        print(even)

# find odd no in lst
lst = [2,13,14,15,16,20,30]
for odd in lst:
    if odd % 2 !=0:
        print(odd)

# addition and sub using function
a = int(input("enter 1st no:"))
b = int(input("enter 2nd no:"))
def addition(a, b):
    sum = a + b
    print(sum)

addition(a,b)

# calclate area of circle using function
r = int(input("enter radius:"))
def area_circle(r):
    area = 3.14*r*r
    print("area of circle =",area)

area_circle(r)

#calculate simple intrest

def intrest (principal,rate, time):
    interest = (principal*rate*time)/100
    total_amount= principal + interest
    print("interest =",interest)
    print("total amount = ",total_amount)

intrest(10000,5,10)

# create dict of countries and capital
# print key value 
cont_cap ={
    
    "India" : "Delhi",
    "japan" : "tokyo",
    "thailand" : "bangkok"
}

def get_capital(cont_cap,capital):
    capital = cont_cap.get(capital)
    print("capital is = ",capital)

get_capital(cont_cap,"thailand")

# create student dict
# get thier marks using name and roll no
std_dict = {
    "name": "abc",
    "roll_NO": 10,
    "marks":100
}

def getmarks(std_dict,marks):
    makrs = std_dict.get(marks)
    print("marks = ",marks)

getmarks(std_dict,100)
