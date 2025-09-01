# class User:
#     def __init__(self,name, surename, password):
#         self.name = name
#         self.__surename = surename
#         self.__password = password
#
#     def passwords(self):
#         return self.name, self.__password, self.__surename
#
#
#
# user = User('erbol','iseav',1234567)
# print( user.passwords())



class BankAccount:
    def __init__(self, owner, minus: int):
        self.owner = owner
        self.minus = minus
        self.balance = 0
    def deposit(self, amounnt):
        self.balance = amounnt

    def get_balance(self):
        return f'балансыныз {self.balance} сомго толукталды'

    def min(self):
        if self.minus > self.balance:
            print( f'баланста акча жетиштуу эмес')

        else:
            print(self.balance - self.minus)


acc = BankAccount('erbol',500)
acc.deposit(500)
print(acc.get_balance())
acc.min()

