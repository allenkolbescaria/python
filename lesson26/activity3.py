class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=parrot("blu",10)
mul=parrot("mul",15)
print("blu is a ",parrot.species)
print("mul is too a ",parrot.species)
print("{} is {} years old ".format(mul.name,mul.age))
print("{} is {} years old".format(blu.name,blu.age))