class Student:
    total_students=0
    def __init__(self,name,age,clas,sec):
        self.name=name
        self.age=age
        self.clas=clas
        self.sec=sec
    def __str__(self):
        s=f"""
        name={self.name}
        age={self.age}
        class={self.clas}
        sec={self.sec}
"""
        return s
    def __repr__(self):
        return f"name:{self.name}"
b1=Student("Teja",21,"py14","A")
b2=Student("Sandeep",21,"py14","A")
print(b1,b2)
l=[b1,b2]
print(l)



