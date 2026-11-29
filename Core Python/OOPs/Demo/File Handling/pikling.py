import pickle
class Student:
    def __init__(self, rNo, name, marks):
        self.rollNo = rNo
        self.name = name
        self.marks = marks
    # def setRno(self, nrNo):
    #     self.rNo = nrNo
    # def getName(self):
    #     return self.name
    # def setName(self, nName):
    #     self.name = nName
    # def getName(self):
    #     return self.name
    def setName(self, nName):
        self.name = nName
    def getName(self):
        return self.name
    def __str__(self):
        return f"{self.rollNo} {self.name} {self.marks}"
e1 = Student(12, 'Radha', 67)
e2 = Student(13, 'Rani', 68)
# with open('abcde.txt', 'w') as f:
#     # f.write(e1)                             # TypeError: write() argument must be str, not Student
#     f.write(str(e1))

# with open('abcde.txt', 'r') as f:
#     d = f.read()
#     print(d)
#     # d.setName('Virat')
#     dlist = d.split()
#     print(dlist)
#     id = int(dlist[0])
#     name = dlist[1]
#     marks = dlist[2]
#     e1 = Student(id, name, marks)
#     e1.setName('Rani')
#     print(e1)


        
# with open('abc.dat','wb+') as f:
#     pickle.dump(e1,f)
#     f.seek(0)
#     d = pickle.load(f)
#     print(d)
#     print(type(d))
#     d.setName('Priya')


with open('abc.dat','wb+') as f:
    pickle.dump(e1,f)
    pickle.dump(e2,f)
    f.seek(0)
    d1 = pickle.load(f)
    d2 = pickle.load(f)
    print(d1)
    print(d2)
    