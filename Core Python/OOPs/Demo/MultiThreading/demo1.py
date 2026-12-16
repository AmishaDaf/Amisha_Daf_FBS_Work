from time import sleep
from threading import Thread

class Demo1(Thread):
    def run(self):
        for i in range(5):
            print('Amisha')

class Demo2(Thread):
    def run(self):
        for i in range(5):
            print('Gauri')
d1 = Demo1()
d2 = Demo2()
# d1.run()
# d2.run()
d1.start()
d2.start()
d1.join()
d2.join()
print('I am in Main thread')