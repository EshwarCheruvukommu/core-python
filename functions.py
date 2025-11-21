# def sum(a,b):
#     print(a+b)
#     return "hello"
# print(sum(10,10))

# def sum(a,b):
#     print(a+b)
#     return #-------->returns none
# print(sum(10,10))

# def add(a,b):
#     return a+b #----------> we can use return
# print(add(10,10))

# def add():
#     print("hi")
# print(add())

# def bill(price,gst = 0.18):
#     total_bill = (price+0.18*price)
#     return total_bill
# print(bill(250,0.30))

# a = lambda:"hi"
# print(a())
# a = lambda:print("hi","welcome")                          #----> not returning

# def sample():
#     print("hi")
#     return "hi"
# print(sample())

# def demo(x,y):
#     return x+y
# print(demo(10,10))

# a = lambda x,y:x+y   #------->passing parameters and adding them 
# print(a(1,2))


# x = 10
# def show():
#     x=5
#     print(x)
# show()
# print(x)

# def outer():
#     x = 10
#     def inner():
#         print(x)
#     inner()
# outer()

# x = 12
# def f():
#     def g():
#         x=26
#         print(x)
#     g()
#     print(x)
# f()

# x = 12 
# def a():
#     def b():
#         x = 26
#         print(x)
#     b()
#     print(x)
# a()

# def a():
#     global x
#     x = 20
# a()
# print(x)

# def b():
#     print(x)
# b()

# def s1():
#     def s2(): 
#         x = 10
#         print(x)
#     s2()
# s1()

# def a():
#     x = 10
#     def b():
#         nonlocal x
#         x = 20
#         print(x)
#     b()
#     print(x)
# a()


# def a():
#     x = 10
#     def b():
#         x = 20
#         print(x)
#     b()
# a()


# x = "hello"
# for i in range(1,10,3):
#     x+="hi"
# print(x)

# def add(a,b):
#     return a+b
# print(add(2,2))


# def add (*a):
#     print(sum(a))
# add(1,2,3,4,5,6,7,8,8)

# def hi(name="he"):
#     return name
# print(hi())

# def f(**a):
#     return a
# print(f(name="eshwar",place="medchal",dob="22-10-2003"))

# def num():
#     for i in range(1,11):
#         print(i)
# num()

# def greatest(a,b,c,):
#     if(a>b and a>c):
#         print(a,"is greatest")
#     elif(b>a and b>c):
#         print(b,"is greatest")
#     else:
#         print(c,"is greatest")
# greatest(1,5,3)

# op = lambda x,y:x-y
# print(op(20,10))

# y=20
# def s1():
#     x=10
#     print(x)
# s1()

# def s2():
#     print(y)
# s2()

# def s1():
#     x=29
#     def s2():
#         nonlocal x
#         x=28
#         print(x)
#     s2()
#     print(x)
# s1()

# def s1():
#     x=29
#     def s2():
#         nonlocal x
#         x=20
#         print(x)
#     s2()
#     print(x)
# s1()

x="esh"
def na():
    def ha():
        global x
        x="war"
        print(x)
    ha()
    print(x)
na()