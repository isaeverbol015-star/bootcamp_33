# for i in range(2,22,2):
#     print(i)


# IK = ['брюки','очки','плавки', 'ноутбук','зарядниик','загар крем','футболка', 'кроссы', 'брюки','очки','плавки', 'загар крем','футболка','кроссы','брюки',]
# f1 = []
# f2 = []
# for i in IK:
#     if i not in f1:
#        f1.append(i)
#     else:
#         f2.append(i)
# print(f'алган буюмдарым {f1}\n\n уйго калган буюмдар {f2}')

menu = ['lagman-150som','plov-300som','borsh-105som','manty-400som']
f1 = ['besh-barmak - 280 som']
f2 =  ['manty - 310 som']
menu.remove('borsh-105som' )
menu.remove('manty-400som')
for i in menu:
    if i not in  f1:
        f1.append(i)
    else:
        f2.append(menu)
print(f'менюдагы тамактар{f1,f2}')


# mix = ['яблоко', 'картошка', 'лимон', 'помидор', 'шоколад', 'вишьня', 'конфет', 'дыня', 'абрикос', 'тыква', 'мармелад']
# num1 = []
# num2 = []
# num3 = []
# a1 = [0, 2, 5, 7, 8]
# a2 = [4, 6, 10]
# a3 = [1, 3, 9]
# for i in a1:
#     num1.append(mix[i])
# for i in a2:
#     num2.append(mix[i])
# for i in a3:
#     num3.append(mix[i])
# print(f'фрукты{num1} \n\n сладости{num2} \n\n овощи{num3} ')

















