number = int(input('Insert number from 1 to 100:'))

if number > 100 or number < 1:
    print('Unnacceptable')
else:
    if number % 3 == 0:
        print('Fizz', end = ' ')
    if number % 5 == 0:
        print('Buzz')