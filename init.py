class Bank:
    def __init__(self,n,a):
        self.name=n
        self.acc=a
        self.bal=0
    def __str__(self):
        s=f"""name={self.name}
AccountNo={self.acc}
Balanace={self.bal}"""
        return s
b1=Bank("Teja",900000)
print(b1)
