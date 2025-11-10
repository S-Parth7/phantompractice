def addition(a,b):
    print(a, '+', b, '=', a + b)
def subs(a,b):
    print(a, '-', b, '=', a - b)
def multi(a,b):
    print(a, 'x', b, '=', a * b)
def div(a,b):
    try:
        print(a, '/', b, '=', a / b)
    except ZeroDivisionError:
        print('Cannot be divided by Zero')
def frac(a,b):
    try:
        print(a, '/', b, '=', a // b)
        print('Remainder = ', a % b)
    except ZeroDivisionError:
        print('Cannot be divided by Zero')
def power(a,b):
    print(a, '^', b, '=', a ** b)

while True:
    print('Enter 1 for addition')
    print('Enter 2 for substraction')
    print('Enter 3 for multiplication')
    print('Enter 4 for division')
    print('Enter 5 for fraction')
    print('Enter 6 for exponential')
    print('Enter 7 to exit')
    try:
        k = int(input('enter your choice: '))
        i = float(input('Enter the first number: '))
        j = float(input('Enter the second number: '))
        if k == 1:
            addition(i,j)
        elif k == 2:
            subs(i,j)
        elif k == 3:
            multi(i,j)
        elif k == 4:
            div(i,j)
        elif k == 5:
            frac(i,j)
        elif k == 6:
            power(i,j)
        elif k == 7:
            break
        else:
            print('Incorrect choice')
    except ValueError:
        print('Please enter only numbers')
