username = "chaiaurcode"

def func():
    username = "chai"   # identation is scope in python.
    print(username)
print(username)
func()

x = 99
# def fun2(y):
#     z = x+y
#     return z
# result = fun2(1)
# print(result)

# def func3():
#     global x
#     x = 88

# func3()
# print(x)



def f1():
    x = 88
    def f2():
        print(x)
    return f2
myResult = f1()
myResult()

def chaicoder(num):
    def actual(x):
        return x ** num
    return actual


f = chaicoder(2)
g = chaicoder(3)

print(f(3))
print(g(3))