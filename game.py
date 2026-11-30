import random
print("wellcome")
print("-----winning rule-----\n")
print("rock vs paper -> paper wins")
print("rock vs scissors -> rock wins")
print("paper vs scissors -> scissors wins\n")

print("choose an option: \n1. rock \n 2. paper \n 3.scissors \n 4.quite")

ch = int(input("enter your choise:"))
print("user choice ==", ch)

comp_ch = random.randint(1,3)
print("comp choice ==", comp_ch)
if ch == comp_ch :
    print("tie")
elif ch == "rock" and comp_ch == "scissors":
    print("you win !")
elif ch == "paper" and comp_ch == "rock":
    print("you win !")
elif ch == "scisors" and comp_ch == "paper":
    print("you win !")
elif ch == "quite":
    print("thanks for playing")
else:
    print("computer wins !")


for i in range (1,11):
    print(5*i)

# swapping of two no
a = 10
b = 20
temp = a
a = b
b= temp
print("a = ", a)
print("b = ", b)