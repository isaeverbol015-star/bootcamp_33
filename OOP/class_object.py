# class Doke:
#     def __init__(self, age, name):
#         self.age = age
#         self. name = name
#
#     def introdunce(self):
#         return f'меня зовут {self.name} мне {self.age} лет'
#
#
# d = Doke('16','Beka')
# print(Doke.introdunce(d) )

# class At:
#     def __init__(self,name: str, age: int):
#         self.name = name
#         self.age = age
#         self.year = None
#
#     def info(self):
#         return self.name ,self.age,self.year
#
#     def jany_jash(self,new_age):
#         self. age = new_age
#
#     def set_year(self,bildim):
#
#         if bildim > 2000 and bildim <=9999:
#             self.year = bildim
#
#         else:
#             print('jyly 2000 oido bolushu kk')
#
#
#
# at = At('Erbol',16)
# at.jany_jash(18)
# at.set_year(2009)
# print(at.info())

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def start_engine(self):
#         return f'двигатель {self.model} {self.brand} {self.year} запущен'
#
# car = Car('V-13','TOYOTA',2000)
# print(Car.start_engine(car))



class BankAccaunt:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        return f'в ваш баланс дополнен на {self.balance} сомов'

    def withdraw(self,amount):
        self.owner = amount
        return f'с баланса вычеслен {amount} сомов'

    def chek_blance(self):
        if self.owner > self.balance:
            return f'на балансе не хвотает денег'
        else:
            print(self.balance - self.owner)




bank = BankAccaunt(5000, 10000)
print(BankAccaunt.chek_blance(bank))

















