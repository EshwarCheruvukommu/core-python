#### Problem Solving ####
# 1) check num is even or not
# num = 2528
# if(num % 2 == 0):
#     print(num,"is even")
# else:
#     print(num,"is not even")

# 2) to print factors of a number
# num = 30
# num1 = []
# for i in range(1,num):
#     if(num%i == 0):
#         num1+=[i]
# print(num1,end= " ")

# num = 30
# i = 1
# while(i <= num):
#     if(30%i == 0):
#         print(i,end=" ")
#     i+=1

# 3)check num is perfect num or not

# num = int(input("enter a number :"))
# sum = 0
# for i in range(1,num):
#     if(num%i==0):
#         sum+=i
# if(sum == num):
#     print(num,"is a perfect number")
# else:
#     print(num,"is not a perfect number")

# 4) prime number
# num = int(input("enter number :"))
# for i in range(2,num):
#     if(num%i==0):
#         print(num,"is not a prime")
#         break
# else:
#     print(num,"is a prime")

# for i in range(1,101):
#     for j in range(2,i):
#         if(i%j == 0):
#             break
#     else:
#         print(i)

# 5) perfect square
# num = int(input("enter a number :"))
# x = (num**0.5)
# if(x*x == num):
#     print("per sqr")
# else:
#     print("not per sqr")

# 6)sunny number
# a number n is called a sunny number when n+1 is a perfect square
# num = int(input("enter a number :"))
# num1 = num+1
# sqr = num1**0.5
# if(sqr == int(sqr)):
#     print("sunny")
# else:
#     print("not sunny")

# 7)neon
# num = int(input("enter a number :"))
# sqr = num*num
# sum = 0
# while(sqr>0):
#     id = sqr%10
#     sum=sum+id
#     sqr=sqr//10
# if(num == sum):
#     print(num,"is neon")
# else:
#     print(num,"is not neon")

#######################################################################################

# s = "Geeks"
# for i in range(0,len(s),2):
#     print(s[i])

# x = 3
# while(x>=0):
#     print(x)
#     x-=1

# n1 = 6
# n2 = 2
# for i in range(1,11):
#     t1 = n1*i
#     t2 = n2*i
#     print(t1 - t2,end=" ")


# num = int(input("enter a number :"))
# a = 0
# b = 1
# print(a)
# print(b)
# for i in range(2,num):
#     c = a + b
#     a = b
#     b = c
#     print(c)


# num = int(input("enter a number :"))
# sum = 0
# for i in range(1,num):
#     if(num%i==0):
#         sum+=i
# if(sum == num):
#     print(num,"is a perfect number")
# else:
#     print(num,"is not a perfect number")

# str = "1234CHERkomm@@$$"
# symbols = 0
# upper = 0 
# lower = 0
# digit = 0
# for i in str:
#     if(i.isdigit()):
#         digit+=1
#     elif(i.islower()):
#         lower+=1
#     elif(i.isupper()):
#         upper+=1
#     else:
#         symbols+=1

# print("digits are",digit)
# print("lowers are",lower)
# print("uppers are",upper)
# print("symbols are",symbols)

# def fact(num):
#     factorial=1
#     for i in range(1,num+1):
#         factorial*=i
#     print(factorial)
# fact(3)

# def fact(num):
#     i = 1
#     factorial = 1
#     while(i<=num):
#         factorial*=i
#     print(factorial)
#     i+=1
# fact(3)

# str1 = str(input("enter a string :"))
# vowels = ['a','e','i','o','u']
# count = 0
# for i in str1:
#     if(i in vowels):
#         count+=1
# print(f"vowels in {str1} are {count}")


# def a(str):
#     rev = ""
#     for i in range(len(str)-1,-1,-1):
#         rev+=str[i]
#     if(rev == str):
#         print(str,"is palindrome")
#     else:
#         print(str,"is not a palindrome")
# a("madam")

# def armstrong(num):
#     num1=num
#     num2=num1
#     count = 0
#     while(num>0):
#         id = num%10
#         count+=1
#         num//=10
    
#     sum = 0
#     while(num1>0):
#         id = num1%10
#         sum+=id**count
#         num1//=10

#     if(sum == num2):
#         print(num2,"is armstrong number")
#     else:
#         print(num2,"is not a armstrong number")
# armstrong(370)


# def operator():
#     num1 = float(input("enter first number :"))
#     num2 = float(input("enter second number :"))
#     operation = (input("enter operation to perform :('+','-','*','/')"))

#     if(operation == '+'):
#         print(num1+num2)

#     elif(operation == '-'):
#         print(num1 - num2)
    
#     elif(operation == '*'):
#         print(num1 * num2)

#     elif(operation == '/'):
#         print(num1 / num2)

#     else:
#         print("enter valid operation")
# operator()

# def vow(str):
#     vowe = 0
#     conso = 0
#     vowels = ['a','e','i','o','u']
#     for i in str:
#         if(i in vowels):
#             vowe+=1
#         else:
#             conso+=1
#     print(vowe)
#     print(conso)
# vow("aeioush")


# def fn(str):
#     rev = ""
#     for i in range(len(str)-1,-1,-1):
#         rev+=str[i]
#     print(rev)
# fn("rawhse")


# while True:
#     print("menu")
#     print("1.prime")
#     print("2.palindrome")
#     print("3.exit")
#     choice = int(input("enter choice (1-3) :"))

#     if(choice == 1):
#         n1=int(input("enter a number :"))
#         for i in range(2,n1):
#             if(n1%i!=0):
#                 print("prime number")
#                 break
#             else:
#                 print("not a prime number")

#     elif(choice == 2):
#         num = int(input("enter a number :"))
#         num1 = num
#         rev = 0
#         while(num>0):
#             id=num%10
#             rev*=10+id
#             num//=10
#         if(rev == num):
#             print(num1,"is palindrome")
#         else:
#             print(num1,"is not a palindrome")

#     else:
#         print("exit")
#         break

               
# n = int(input("enter a number :"))
# sqr = n**0.5
# if(sqr**2 == n):
#     print(n,"is per sqr")
# else:
#     print(n,"is not per sqr")

# def Sum(n):
#     total = 0
#     i = 1
#     while i <= n:
#         total += i
#         i += 1
#     print(total)
# Sum(5)

# def Vowels(str1):
#     count=0
#     Vow = "AEIOUaeiou"
#     for i in Vow:
#         if i in str1:
#             count+=1
#     print(count)
# Vowels("aeiouAEIOU")


# a = [1,2,3,3,4,4,3,2,1,2,3,2,1]
# dup = []
# for i in a:
#     if i not in dup:
#         dup.append(i)
# print(dup)

class Vehicle:
    def __init__(self,vehicle_no,model,year,vehicle_type):
        self.vehicle_no=vehicle_no
        self.model=model
        self.year=year
        self.vehicle_type=vehicle_type
    
    def vehicle_age(self):
        pass

    def service_cost(self):
        pass

    def display(self):
        pass



