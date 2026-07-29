class C:
    def __init__(self,n):
        self.name=n
    def display(self):
        print(self.name)
    def __str__(self):
       return self.name
c1=C("Teja")
c1.display()
print(c1,10,20)