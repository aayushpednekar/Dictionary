class person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = person("Alice", 30)
p_name = p1.name
print("Name = ",p_name)  

p_age = p1.age
print("Age = ",p_age)

depart = p1.dept
print("Department = ",depart)