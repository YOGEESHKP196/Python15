# Decorators in Python
def fun():
    print("Lion is Back")
var1 = fun
var1()

def fun1():
    print("Tiger is Back")
var2=fun1
var2()

def fun2():
    def fun3():
        print("Subscribe to my Channel")
    return fun3()
fun2()


