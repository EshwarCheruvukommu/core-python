######## operators in python#### operators are the symbols which is used for data manipulation
# 1) arithmetic operator
# "+","-","*","/","%","//","**"

#2) compariosion/relational operator: these operators are used to compare two values & returns boolean i.e(T/F)
#   "=="--->equal to symbol
#   "!="-->not equal
#   ">="  -->greater than
#   "<=" ---> lesser than
# print(3==3.0)
# print(4!=5)
# print(79>79.0)
# print(54<70)
# print(30>=30)

#######practice####
# print(3!=3.0)
# print(9=='9')
# print(57>76)
# print(99<176)
# print(25<=25)
# print(194>=215)

# 3) Logical operators: these op are used to compare two conditions and returns a boolean values
#  "AND", "OR", "NOT"

## "AND" operator--> T,T-->T  remaining all false
# a = 10
# b = 15
# print(a>5 and b==15)
# print(a!=5 and b>10)
# print(a>=10 and b<15)
# print(a<4 and b!=10)
# print(a!=10 and b!=15)

#EXAMPLE:
# a = int(input("Enter a number :"))
# b = int(input("Enter another :"))
# print(a==b and b<5)
# print(a!=10 and b==15)
# print(a>5 and b!=A)
# print(a>25 and b<21)


## "OR" operator ---> T,T-->T  T,F-->T  F,T-->T  F,F-->F

# a = 10
# b = 15
# print(a>5 or b==15)
# print(a!=5 or b>10)
# print(a>=10 or b<15)
# print(a<4 or b!=10)
# print(a!=10 or b!=15)
# print(5>5 or 10!=10.0)
# print(12>=11 or 15<16)
# print(24>=20 or 12.0<11.9)

###### NOT operator#######
# T-->F , F-->T

# print(not False)  --> a = {},a = ""----->it considers false if we didnt assign anything 
# print(not True)

# x = 10
# y = 5
# print(not(x>y))
# print(not(x<y))

# 4) assignment operators 
# a = 10                             
# a+=10 ---->addition
# print(a)

# b = 20
# b-=10---->subtraction
# print(b)

# c = 10
# c*=5--->multi
# print(c)

# d = 20
# d/=10----->division
# print(d)

# e = 20
# e//=10--->floor division
# print(e)

# f = 30
# f%=5----->module
# print(f)

# g = 18
# g**=2------>exponential
# print(g)

# a =125
# a+=25
# print(a)
# a-=123
# print(a)
# a*=2
# print(a)

###5)BITWISE OPERATOR: It operates bit by bit on the data.Bit stands for binary digit
# ,it represents smallestvalue of data i.e 0&1
# ---> "&" Bitwise AND: T,T-->T,remaining all false

# print(bin(5))  #--->here bin() is used for giving the binary value
# print(bin(3))

# a = 9
# b = 10
# print(bin(a)) 
# print(bin(b))
# print(a & b, bin(a&b))

# #----> Bitwise OR "|" T,F--T where one condition is T it returns T
# a = 7
# b = 9
# print(bin(a)) 
# print(bin(b))
# print(a | b,bin(a|b))

# #---> Bitwise XOR "^"  T,T-->F  T,F-->T  F,T-->T  F,F-->F
# a = 6
# b = 9
# print(bin(a))
# print(bin(b))
# print((a^b),bin(a^b))

# #------> Bitwise NOT "~":    T-->F,   F-->T reverse
# print(~6)

# #practice
# print(26&23)
# print(17|24)
# print(17^24)
# print(~45)
# print(68<<2)
# print(56>>3)

#----->IDENTITY OPERATOR 
# we have two operators in identity "is" & "is not"
# x  = 10
# y = 15
# print(x is y)

# x = 10
# y = 10
# print(x is y)

# x = 10
# y = 10
# print(x is not y)

#### MEMBERSHIP 
############ "in" & "not in"
# a = [1,2,3,4,5]
# print(4 in a)
# print(6 not in a)

#############Terinary operator##############
#it is similar to if-else.
# we can use terinary operator for simple and short conditions based operation.
# we can assign value to a variable based on the condition using terinary operator.

#syntax: Truestatement if True else False statement

# is_login=True 
# print("login successful") if is_login else print("invalid")

# a = 100
# b = 20
# print(a,"is largest") if a>b else print(b,"is largest")

# user = "admin"
# role = "admin_role" if user == "admin" else "employee" 
# print(role)



