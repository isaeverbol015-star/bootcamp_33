# def ar():
#     try:
#         while True:
#             print('erbol')
#     except KeyboardInterrupt:
#         return 'ostanovka v ruchnuu'
# print(ar())


# def деньги():
#
#     summa  = [ 500, 1000,1500, 2000]
#     while True:
#         try:
#             a1 = int(input('Введите сумму  '))
#             if a1 in summa:
#                 print('Выдача суммы.')
#                 break
#             else:
#                 print('Такую сумму невозможно снять.')
#                 Otvet = input('Вы хотите повторить попытку? (да/нет): ').strip().lower()
#                 if Otvet != 'да':
#                     print('Операция завершена.')
#                     break
#         except ValueError:
#             print(' Введите целое число.')
#
# деньги()



# def calculator():
#     while True:
#         try:
#             san1 = int(input("Введите первое число: "))
#             san2  = int(input("Введите второе число: "))
#             operation = input("Выберите операцию (+, -, *, /): ")
#
#             if operation == '+':
#                 result =  + san2
#             elif operation == '-':
#                 result = san1 - san2
#             elif operation == '*':
#                 result = san1 * san2
#             elif operation == '/':
#                 if san1 == 0:
#                     raise ZeroDivisionError("На ноль делить нельзя!")
#                 result = san1  / san2
#             else:
#                 raise ValueError("Недопустимая операция.")
#
#             print(f"Результат: {result}")
#             break
#         except ValueError :
#             print(f"Ошибка: {ValueError}")
#             print("Пожалуйста, введите корректные числа и операцию.")
#         except ZeroDivisionError :
#             print(f"Ошибка: {ZeroDivisionError}")
#             print("Попробуйте снова :)")
#
# calculator()
