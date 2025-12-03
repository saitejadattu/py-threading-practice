# class Chai:
#     def __init__(self, type_, strength):
#         self.type = type_
#         self.strength = strength
    

# class GingerChai(Chai):
#     def __init__(self, type_, strength):
#         super().__init__(type_, strength)
    

# class Chai:
#     @staticmethod
#     def masalaChai(text):
#         return (text)

# chai = Chai()
# print(chai.masalaChai("ok"))
# class Chai:
#     def make(flavor):
#         print(flavor)

# chai = Chai()
# chai.make("masala")   # inserts self


# class Chai:
#     # @classmethod
#     def __init__(self, type_, level, quantity):
#         self.type = type_
#         self.level = level
#         self.quantity = quantity

# chai = Chai("masala chai", "medium", "100ml")
# print(chai.__dict__)


class Value:
    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age + 2
    @age.setter
    def age(self, age):
        if 1 < age < 6:
            return age
        else:
            raise ValueError("error roy")
        
Age = Value(4)
Age.age = 7
print(Age.age)