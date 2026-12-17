from time import sleep
from threading import Thread


def fun1():
    for i in range(5):
        print('Amisha')
        sleep(1)


def fun2():
    for i in range(5):
        print('Gauri')
        sleep(1)

t1 = Thread(target=fun1)
t2 = Thread(target=fun2)
t1.start()
t2.start()
