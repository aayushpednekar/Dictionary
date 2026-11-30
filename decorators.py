def deco(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper

@deco
def greet():
    print("hello world!!")

greet()

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():    
    return "Hello World"

@changecase
def otherfunct():
    return "Bye Bye"

print(myfunction())
print (otherfunct())