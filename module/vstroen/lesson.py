"""
убакыттар менмн иштоо
datatime циясы дата мн убакыттын комбинациясы
date -> датанын озун чыгарат (саат.минута.жб)
time -> убакыт

"""
from datetime import datetime

a1 = datetime.now()
a2 = datetime(2026, 6,15)
a3 = a2 - a1
print(a3)

