# for i in range(2,101,2):  #-->even from 1 to 100
#     print(i, end =" ")      

# Using a for loop and range
# original = "hello"
# reversed_string = ""

# for i in range(len(original) - 1, -1, -1):
#     reversed_string += original[i]

# print("Reversed string:", reversed_string)


for i in range(1,21):
    if(i%5==0):
        print(i)

# for i in range(1,101):
#     print(i,end = " ")

# sum = 0 
# for i in range(11):
#     sum+=i
#     print(sum)

# i = 1
# while(i<=10):
#     if(i%2 == 0):
#         print(i)
#         i+=1

# n = int(input("enter a number :"))
# for i in range(1,21):
#     print(n*i,end =" ")


# animal = "camel"
# a = len(animal)
# for i in range(1,a):

#     print(animal[:i])

# for i in range(1,101):
#     if(i%3 == 0 and i%5 == 0):
#         print(i)

# for i in range(1,21):
#     if(i == 13):
#         break
#     print(i)

# str = "abcdeiou"
# vow = "aeiou"
# for i in str:
#     if i not in vow:
#         print(i)

# lst = ["student","mentor","lead","admin","source"]
# for i in lst:
#     if(i == "admin"):
#         break
#     print(i)

# for i in range(1,51):
#     if(i%2 == 0):
#         if(i%6 == 0):
#             continue
#         print(i)

# for i in range(50):
#     if(i%7 == 0):
#         if(i%3 == 0):
#             continue
#         print(i)


# sum = 0
# for i in range(1,100):
#     sum+=1
#     if(sum == 100):
#         break
#     print(sum)

# total = 0
# while True:
#     num = int(input("Enter a number: "))
#     total += num

#     if total > 100:
#         print("Sum exceeded 100. Breaking the loop.")
#         break
#     else:
#         print("Current sum:", total)

# for i in range(1,101):
#     if(i%3==0 or i%5==0):
#         continue
#     print(i)


# str = "123456789"
# for i in str:
#     if

# str = input("enter a string :")
# for i in str:
#     if i.isdigit():
#         break
#     print(i)

# for i in range(1,101):
#     for j in range(2,i):
#         if(i%j == 0):
#             break
#     else:
#         print(i)

# n = 17
# for i in range(2,n):
#     if(n%2 == 0):
#         print("not prime")
#         break
# else:
#     print("prime")


######### while loop practice##########
# i = 1
# while(i<=100):   -----------> even numbers
#     if(i%2==0):
#         print(i)
#     i+=1


# num = 1233212
# num1 = num
# rev = 0
# while(num > 0):
#     id = num%10
#     rev = rev*10+id
#     num = num//10
# print(rev)

# if(num1 == rev):
#     print("palindrome")
# else:
#     print("not a palindrome")

# num = 1537847635
# len = 0
# while(num > 0):
#     id = num%10
#     len+=1
#     num = num//10 
# print(len)

# num = 1233345
# num1 = num
# num2 = num1
# len = 0
# while(num>0):
#     id = num%10
#     len = len+1
#     num = num//10

# sum = 0
# while(num1 > 0):
#     id = num1%10
#     sum = sum+id**len
#     num1 = num1//10
# print(sum)

# if (sum == num2):
#     print("is armstrong number")
# else:
#     print("is not a armstrong number")

# num = int(input("enter a number :"))
# i = 1                  #----->table
# while(i <= 10):
#     print(num*i)
#     i+=1

# num = 12345678
# sum = 0
# while(num > 0):
#     id = num%10  ---->sum of even
#     if(id%2 == 0):
#         sum+=id
#     num = num//10
# print(sum)


# num = int(input("enter a number :"))  ------->factors
# num2 = []
# for i in range(1,num):
#     if(num%i == 0):
#       num2+=[i] 
# print(num2) 

# num = 28
# sum = 0
# for i in range(1,num):   #-------->perfect num
#     if(num%i == 0):
#         sum+=i
# if(sum == num):
#     print("sqr")
# else:
#     print("not a sqr")

# num = 10
# rev = num**0.5
# if(int(rev)):
#     print(num,"is perfect square")
# else:
#     print(num,"is not a perfect square")


# num = 1
# while(num<101):
#     print(num)
#     num+=1

# for i in range(1,101):
#     print(i)

# n = int(input("enter a number :"))
# sum = 0
# for i in range(1,n):
#     sum+=i
# print(sum)

# i = 1
# sum = 0
# while(i <= 5):
#     sum+=i
#     print(sum)
#     i+=1

# i = 1
# while(i<=50):
#     if(i%2 == 0):
#         print(i)
#     i+=1

# for i in range(2,51,2):
#     print(i)

# n = int(input("enter a number :"))
# for i in range(1,21):
#     print(f"{n}*{i}={n*i}")

# n = int(input("enter a number :"))
# i = 1
# while(i<=20):
#     print(f"{n}*{i}={n*i}")
#     i+=1

# num = 123456789
# rev = 0
# sum = 0
# while(num>0):
#     id = num%10
#     rev=rev*10+id
#     sum=sum+id
#     num//=10
# print(f"reversal of given number:{rev}")
# print(f"sum of reversed number:{sum}")

# num = 123456789987654321123456789987654321
# count = 0
# while(num>0):
#     id = num%10
#     count+=1
#     num//=10
# print(count)

# while True:
#     num = int(input("enter number :"))
#     if(num>0):
#         break
#     else:
#         print(num)

# n = int(input("enter a number :"))
# a = 0
# b = 1
# print(a)
# print(b)
# for i in range(2,n):
#     c = a + b
#     a = b
#     b = c
#     print(c,end= " ")

# n = int(input("enter a number :"))
# for i in range(2,n):
#     if(n%2 == 0):
#         print(n,"is a not prime number")
#         break
# else:
#     print(n,"is  a prime number")

# for i in range(1,51):
#     for j in range(2,i):
#         if(i%j==0):
#             break
#     else:
#         print(i)


# for i in range(1,101):
#     if(i%3 == 0 and i%5 == 0):
#         print(i,end=" ")

# i = 1
# while(i <= 100):
#     if(i%3==0 and i%5==0):
#         print(i,end=" ")
#     i+=1



# while True:
#     print("menu")
#     print("1.sqr")
#     print("2.cube")
#     print("3.exit")
#     choice = input("enter choice from (1-3) :")
#     n = int(input("enter a number :"))
#     if(choice == 1):
#         print(n**2)
#     elif(choice == 2):
#         print(n**3)
#     elif(choice == 3):
#         print("exit")
#         break
    
# pwd = 1234
# attempts = 3
# while(attempts>0):
#     user_pwd = int(input("enter pwd :"))
#     if(pwd == user_pwd):
#         print("login successful")
#         break
#     else:
#         attempts-=1
#         print("unsucess login attempts ,remaining attempts is",attempts)
#     if(attempts == 0):
#         print("account locked")

# num = "123456789"
# rev = ""
# for i in range(len(num)-1,-1,-1):
#     rev=rev+num[i]
# print(rev)

# num = 123456789
# rev= 0
# while(num>0):
#     id=num%10
#     rev=rev*10+id
#     num//=10
# print(rev)

# num = 12343212
# num1 = num
# rev = 0
# while(num>0):
#     id=num%10
#     rev=rev*10+id
#     num//=10
# if(num1 == rev):
#     print("is palindrome")
# else:
#     print(" not palindrome")

# str = "madama"
# rev = ""
# for i in range(len(str)-1,-1,-1):
#     rev+=str[i]
# if(rev == str):
#     print("palindrome")
# else:
#     print("not a palindrome")

# num = 12
# fact = []
# sum = 0
# for i in range(1,num):
#     if(num%i ==0):
#         sum+=i
# if(sum == num):
#     print(num,"is per num")
# else:
#     print(num,"is not per num")

# num = 123
# sum = 0
# while(num>0):
#     id=num%10
#     sum+=id
#     num//=10
# print(sum)


# n = 12
# sum=0
# for i in range(1,n+1):
#     if(i%2==0):
#         sum+=i
#     print(sum)

# num = [1,2,3,4,5,6,7,8,9]
# sum=0
# for i in num:
#     if(i%2==0):
#         sum+=i
# print(sum)

# sum=0
# for i in range(1,3):
#     sum+=i
# print(sum)

# i = 0
# sum = 0
# while(i<=3):
#     sum+=i**2
#     i+=1
# print(sum)

# sum=0
# for i in range(39,9,-2):
#     sum+=i**2
# print(sum)

# a = "eshwar"
# rev = ""
# for i in range(len(a)-1,-1,-1):
#     rev+=a[i]
# print(rev)        
        
# a = "SOMETHING"
# rev=""
# for i in a:
#     rev+=f"_{i}-"
# print(rev)

# a = ['h','e','l','l','o']
# rev=""
# for i in range(len(a)-1,-1,-1):
#     rev+=f"_{a[i]}"
# print(rev)

# num = 12548
# count = 0
# while(num>0):
#     ld=num%10
#     count+=1
#     num//=10
# print(count)

# num = 153
# num1 = num
# num2 = num1
# len = 0
# while(num>0):
#     ld=num%10
#     len+=1
#     num//=10
# sum = 0
# while(num1>0):
#     ld=num1%10
#     sum=sum+ld**len
#     num1//=10

# if(num2==sum):
#     print("arm")
# else:
#     print("not")











