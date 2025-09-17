#args
def fun(x,y):
    print(x,y)
fun(5,5)

def fun1(*args):
    print(args)
    print(type(args))
fun1(2,5,6)

def fun2(*args):
    print(type(args))
    print(args)
fun2("Yogee")

def fun3(*args):
    print(args)
    print(type(args))
fun3(*"Yogee")

