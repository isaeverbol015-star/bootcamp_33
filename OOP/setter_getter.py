"""
setter getter
салуу коргозуу
"""
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def get_name(self):
#         return self.name
#
#     def set_name(self, new_name):
#         self.name = new_name
#
#     def get_age(self):
#         return self.age
#
#     def set_age(self, new_age):
#          self.age = new_age
#
#
#
# person = Person('Sanjar', 17)
# (person.set_name('Sancho'))
# print(person.get_name())
# (person.set_age(18))
# print(person.get_age())


class Person:
    def __init__(self, name, age):
        self._name = name
        self.age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def set(self,value):
        self._name = value

person = Person('Asan',18)
person.name = 'Aske'
print(person.name)




