# class Person:
#     def __init__(self,name,age):
#         self.__name=name
#         self.__age=age
#     def get_name(self):
#         return self.__name
#     def get_age(self):
#         return self.__age
# p=Person("Aziz",16)
# print(p.get_name())
# print(p.get_age())
# print(p)

# #2
# import random
# class BankCard:
#     def __init__(self, holder_name, card_number, date, type, bank):
#         self.holder_name = holder_name
#         self.card_number = card_number
#         self.date = date
#         self.type = type
#         self.bank = bank
#         self.__balance = 0
#         self.__password = '0707'
#         self.__cvv = random.randint(100, 999)

#     def get_balance(self):
#         return self.__balance
    
#     def set_balance(self, amount):
#         self.__balance += amount

# card1 = BankCard('Azizov Bobur', '9860 2323 5566 7777', '12/30', 'Humo', 'Kapitalbank')
# print(card1.holder_name)
# print(card1.get_balance())
# card1.set_balance(1500000)
# print(card1.get_balance())
#3
# class Animal:
#     def __init__(self, name):
#         self._name = name   

# class Dog(Animal):
#     def get_name(self):
#         print("Itning ismi:", self._name)

# dog = Dog("Bobik")

# print(dog.get_name())

# import random
# class Telparol:
#     def __init__(self,tel_parol):
#         self.__tel_parol=tel_parol
#         self.__parol=1429
#         self.__cvv = random.randint(100, 999)
#     def get__pasword(self):
#         return self.get__pasword
#     def set__pasword(self,yangi_parol=123):
#         return self.__yangi_parol
# t=Telparol(123)
# print(t.get__pasword)
# print(t)
















