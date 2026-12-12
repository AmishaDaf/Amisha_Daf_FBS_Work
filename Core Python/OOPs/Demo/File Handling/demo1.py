# f = open("abc.txt",'r')
# d = f.read()                    # File is opening       # second line       ### <class 'str'>       
# d = f.readline()                    # File is opening       #                    ### <class 'str'>
# d = f.readlines()                    # ['File is opening\n', 'second line']       ###  <class 'list'>              
# print(d)
# print(type(d))
# f.close()
# # print(f.readlines())            # ValueError: I/O operation on closed file.



# f = open('ABCD.txt','w')
# f.write('I am good in EVS')     # I am good in EVS



# f = open('ABCD.txt','a')
# f.write('\nI am good in Maths')     # I am good in EVS          # I am good in Maths



# with open('abc.txt','r+') as f:
#     f.write('MI')
#     d = f.read()
#     f.write('KKR')
#     print(d)            # MIB won the match...KKR


with open('abc.txt','a+') as f:
    print(f.tell())
    f.seek(19)
    d = f.read()
    print(d)
    print(f.tell())