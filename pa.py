number = int(input('Insert number:'))
power = int(input('Insert power:'))

match power:
    case 1: print(number)
    case 2: print(number**2)
    case 3: print(number**3)
    case 4: print(number**4)
    case 5: print(number**5)
    case 6: print(number**6)
    case 7: print(number**7)
    case _: print('Unavailible')