from base import *
token="7619376953:AAHU0dyUahlcUsVU91mhwYy2jDttQ9VizX4"
sinf1 = [
    1,2,3,4,5,6,7,8
]

admin=set()

# 5247497294

def admin_add1():
    for i in Read_Admins():
        admin.add(i[1])

def admin_add2():
    admin.clear()
    for i in Read_Admins():
        admin.add(i[1])

