# args & kwargs
def fun(*args, **kwargs):
    print(type(args))
    print(args)
    print(type(kwargs))
    print(kwargs)
dic = {'1':'script', '2':'kiddie'}
fun(*"Yogee", **dic)

def fun1(*args, **kwargs):
    print(type(args))
    print(args)
    print(type(kwargs))
    print(kwargs)
dic1 = {'1':'script', '2':'kiddie'}
fun()
def fun(*args, **kwargs):
    print(args)
    print(kwargs)
dic2 = {'1':'script', '2':'kiddie'}
fun()
