# class B:
#     pass
# b1=B()
# print(b1)
class B:
    def __str__(self):
        return f"Hello"
b1=B()
print(b1)
# k=str(b1)
# print(k)
# print(b1.__str__())
