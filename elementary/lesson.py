# print(2+2)pr
from pkg_resources.extern import names

# prin
# a = 12
# print(a)
# name = 'erbol'
# print(name)
# name =('erbol'
#        )
# age = '16'
# print(name + age)
# my_biography = 'rdol'
# my_age = 16
# result = my_biography,my_age
# print
#
# cup1 = 50
# cup2 = 50
# cup3 = cup1+cup2
# print(cup3)
# name = 'erbol'
# age = 16
# surname = 'isaev'
# adress = 'sokuluk'
# # print(name,age,surname,adress)
#
# cup = 25
# cup2 = 30
# cup3= 40
# resulta = cup+cup2+cup3
# resultb = cup-cup2-cup3
# print(resulta,resultb)

# student = {
#     'last_name': 'Isaev',
#     'first_name': 'Erbol'
# }

wpm = float(input("Сколько у тебя WPM? "))
time = float(input("Сколько времени печатал (число)? "))
unit = input("Это секунды или минуты? (s/m): ").lower()


if unit == "s":
    minutes = time / 60
else:
    minutes = time


chars = wpm * minutes * 5

print(f"\nТы напечатал примерно {int(chars)} символов за {time} {('секунд' if unit=='s' else 'минут')}.")
























