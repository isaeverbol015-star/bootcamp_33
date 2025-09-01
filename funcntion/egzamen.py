# student = {
#     'last_name': 'Isaev',
#     'first_name': 'Erbol'
# }


#'задача №1'

# for i in range(5):
#     f1 = int(input('число учеников'))
#     if f1  > 18:
#         print('исключить учеников')
#     elif f1 < 18:
#         print('набор учеников')
#     else:
#         print('клаасс набран')


#"задача №2"
# for x in range(101):
#     for y in range(101 - x):
#         z = 100 - x - y
#         if 10 * x + 5 * y + z == 100:
#             print(f"{x} {y} {z}")
#             exit()
# print("-1 -1 -1")


#"задача №3"
# x = int(input('башында'))
# y = int(input('акыркы рузультат'))
#
# day = 1
# while x < y:
#     x *= x * 0.1
#     day += 1
#     print(f'{day} куну чуркаганы {y} болот')



# "задача №4"

# while True:
#     f1 = input('парол')
#     if '123' and 'abc' in f1 :
#         print('не повторять')
#     elif f1.isalpha():
#         alpha = True
#         print('пароль должен содержать цифры')
#     elif f1.isdigit():
#         digit = True
#         print('пароль должен слдержать бувы')
#     elif f1.isalnum():
#         num = True
#         print('пароль должен содержать символы')
#     elif len(f1) < 8:
#         print('короткий')
#     else:
#         print('правельный')
#         break

#"задача №5"

# a1 = int(input('число'))
# a2 = int(input('число'))
# a3 = (input('символы (+, -, *, /, //'))
# if a3 == '+':
#     print(a1 + a2)
# elif a3 == '-':
#     print(a1 - a2)
# elif a3 == '*':
#     print(a1 * a2)
# elif a3 == ('/'):
#     print(a1 / a2)
# elif a3 == '//':
#     print(a1 // a2)
#     if a2 != 0:
#         print(a1 / a2)
#     else:
#         print('ошибка')

#"Задача: 6"
# """
# 8 - str, int, float, boole, tuple, dict, set,
#
# """

#7:
# attempts = []
# count = 0
#
# while True:
#     num = input("Введите цифру: ")
#
#     if num.isdigit():
#         num = int(num)
#         attempts.append(num)
#         count += 1
#         if num == 1:
#             break
#     else:
#         print("Пожалуйста, введите целую цифру!")
#         continue
#
# print(f"Количество попыток: {count}")
# print(f"Список попыток: {attempts}")
#
#
# #8:
# """
# dict--
#     'name': 'terminator',
#     'выпуск': None,
#     'режисер': None,
#     'гл актер': 'Arnold .S'
# }
# print(a1)

#tuple--
# a2 = list(a1)
# a2.remove(2)
# print(a2)
 
#list--# IK = ['брюки','очки','плавки', 'ноутбук','зарядниик','загар крем','футболка', 'кроссы', 'брюки','очки','плавки', 'загар крем','футболка','кроссы','брюки',]
# f1 = []
# f2 = []
# for i in IK:
#     if i not in f1:
#        f1.append(i)
#     else:
#         f2.append(i)
# print(f'алган буюмдарым {f1}\n\n уйго калган буюмдар {f2}')

# 'set'
# a1 = {'beka', 'asan','aika','joro','sake'}
# a2 = {'goha','asan','beku','joro', 'saule'}
# print(a1.intersection(a2))

"""


#9:
""
ls, cd, cd .. ,cd .., mkdir, rm -rf, touch, pwd, clear



#10:
# while True:
#     print('uraaa')



# for i in range(2,22,2):
#     print(i)

"""













