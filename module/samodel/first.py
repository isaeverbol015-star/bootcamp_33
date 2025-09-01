def r2():
    while True:
        a1 = int(input('san:'))
        a2 = int(input('san'))
        a3 = input('simvol:+ - // * / % **')
        if a3 == '+':
            print(a1 + a2)
        elif a3 == '-':
            print(a1 - a2)
        elif a3 == '//':
            print(a1 // a2)
        elif a3 == '/':
            print(a1 / a2)
        elif a3 == '*':
            print(a1 * a2)
        elif a3 == '%':
            print(a1 % a2)
        elif a3 == '**':
            print(a1 ** a2)
        elif a1 or a2 == 0:
            print(' na nol ne delitsa')
        a4 = input('hotite prodoljat yes/no')
        if a4 == 'yes':
            continue
        elif a4 == 'no':
            break

r2()
