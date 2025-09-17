def fun1(fun):
    def fun2():
        fun()
        print("World")
    return fun2()
def script():
    print("Script kiddis")
fun1(script)

