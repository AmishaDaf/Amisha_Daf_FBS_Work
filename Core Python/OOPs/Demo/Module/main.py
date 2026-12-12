# 1. Direct import
import Package.module1
import Package.module2
Package.module1.greet('Amisha', 'Welcome')
Package.module2.add(12, 2)

# 2. From Packagename.modulename import member
from Package.module1 import greet
greet('Amisha', 'GM')

# 3. From Packagename.modulename import members
from Package.module2 import add,data
add(12,3)
print(data)

# 4. From Packagename.modulename import all
from Package.module2 import *
add(12, 3)
print(data)

# 5. Alice name
import Package.module1 as m1
import Package.module2 as m2
print(m2.data)
m2.add(12, 3)