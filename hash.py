# s={1,1,1,1,1}
# print(s)
class Bank:
    def __init__(self,name,acc):
        self.name=name
        self.acc=acc
        self.bal=0
    def __hash__(self):
        return hash(self.acc)
    def __repr__(self):
        return f"{self.name} : {self.acc}"
b1=Bank("Satwik",17785)
b2=Bank("Satwik",18909)
k={b1,b2}
print(k)