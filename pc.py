'юзаю файли заради 3ї знижки, по іншому не знаю'

areyouoldenough = 'olddetector.txt'
bill = 0
discount = 0

side = int(input('Select ur side dish(choose number)(insert 3 to skip)\nOptions:\n1.Salad - 5$\n2.Soup - 7$\n'))
match side:
    case 1: bill += 5
    case 2: bill += 7
    case 3: pass
    case _: print('hahaha')
main = int(input('Select ur main dish\nOptions:\n1.Chicken - 10$\n2.Fish - 12$\n'))
match main:
    case 1: bill += 10
    case 2: bill += 12
    case 3: pass
    case _: print('hahaha')
desert = int(input('Select ur desert\nOptions:\n1.Ice Cream - 3$\n2.Fruit - 4$\n'))
match desert:
    case 1: bill += 3
    case 2: bill += 4
    case 3: pass
    case _: print('hahaha')

if main < 3 and side < 3 and desert < 3:
    discount += 10
    if main == 2 and side == 2:
        bill -=2
    if bill > 20:
        discount += 5
'заодно і трай ексепт, щоб уникнути помилки'
try:
    with open(areyouoldenough, 'r') as a:
        if len(a.readlines()) > 3:
            discount += 5
        else:
            with open(areyouoldenough, 'a') as b:
                b.write('Just a generic string\n')
except Exception:
    with open(areyouoldenough, 'a') as b:
        b.write('Just a generic string\n')

print(f'Your bill:{bill * (1 - discount / 100)}$')
print('Your order:', end = ' ')
if side == 1:
    print('Salad,', end = ' ')
if side == 2:
    print('Soup,', end = ' ')

if main == 1:
    print('Chicken,', end = ' ')
if main == 2:
    print('Fish,', end = ' ')

if main == 1 and desert == 1:
    print('Tea,', end = ' ')

if desert == 1:
    print('Ice cream.')
if desert == 2:
    print('Fruit.')


