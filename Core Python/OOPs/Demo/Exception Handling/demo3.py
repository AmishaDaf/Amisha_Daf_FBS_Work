from userDefined import MyException
try:
    n1 = int(input('Enter number 1: '))
    n2 = int(input('Enter number 2: '))
    if n2 > 0:
        print(n1//n2)
    else:
        raise MyException('You entered wrong input in number 2')
except MyException as m:
    print(m)
except Exception as e:
    print(e)
