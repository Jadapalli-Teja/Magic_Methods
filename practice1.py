class Bank:
    def __init__(self,name,accNo,pin):
        self.name=name
        self.accNo=accNo
        self.pin=pin
        self.balance=0
    def __add__(self,o2):
        if o2>0:
            self.balance+=o2
        else:
            print("Invalid amount")
    def __sub__(self,o2):
        if self.is_valid(self.pin):
            if o2>0 and o2<=self.balance:
                self.balance-=o2
            else:
                print("Invalid")
    def __call__(self):
        if self.is_valid(self.pin):
            print(self.name)
            print(self.accNo)
            print(self.pin)
            print(self.balance)
    def __repr__(self):
        if self.is_valid(self.pin):
            return f"name={self.name}"
    def __gt__(self,o2):
        return self.balance>o2.balance
    def __str__(self):
        if self.is_valid(self.pin):
            return f"{self.name}\n{self.accNo}\n{self.balance}"

    @staticmethod
    def is_valid(pin):
        p = int(input())
        if p == pin:
            return True
        else:
            print("Invalid Pin")
e1=Bank("Teja",1000,1432)
e2=Bank("sandeep",1001,1239)
# e1+50000
# e1-80000
# e1-10000
# e1()
l=[e1,e2]
print(l)
# print(e1)

