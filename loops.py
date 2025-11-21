# def mul(a):
#     for i in range(1,11):
#         print(a*i)
# mul(25)

# a = ("hello")
# for i in a:
#     print(i, end = "")

# for i in range(10,0,-1):
#     print(i)

# for i in range(1,12,5):
#     print(i)

# sum=0
# for i in range(1,11):
#     sum+=i**2
# print(sum)

# fact = 1
# for i in range(1,3)
#     fact*=i
# print(fact)


# for i in range(1,21):
#     if(i%3==0):
#         print(i,"is fizz")
#     elif(i%5==0):
#         print(i,"is numbuzz")
#     elif(i%3==0 and i%5==0):
#         print(i,"is fizzbuzz ")
#     else:
#         print(i)


# for i in range(1,21):
#     if(i%3==0 and i%5==0):
#         print(i,"is fizzbuzz ")
#     elif(i%3==0):
#         print(i,"is numbuzz")
#     elif(i%5==0):
#         print(i,"is fizzbuzz ")
#     else:
#         print(i)


#even numbers from 40 t0 20 in reverse order
# for i in range(40,19,-2):
#     print(i, end = " ")


#Print all odd numbers from 30 to 10 in rev order
# for i in range(29,9,-2):
#     print(i, end = " ")

#Find sum of squares of all odd numbers from 1 to 20
# sum = 0
# for i in range(1,21,2):
#     sum+=i*i
# print(sum, end = " ")

# #Find sum of all even numbers from 20 to 40
# sum = 0
# for i in range(20,41,2):
#     sum+=i
# print(sum, end = " ")

#####BREAK#####
# for i in range(1,10):
#     if i == 5:
#         break
#     print(i,"hello")

# for i in range(1,10):
#     print(i)#-------> here 5 also prints because we have given printing i 
                      #efore continue but it doesnt return hello
    # if i == 5:
    #     continue
    # print(i,"hello")


# str = "welcome"
# for x in range(len(str)-1,-1,-1):
#     print(str[x])

# str = "hello"
# str1 = ""
# for x in range(len(str)-1,-1,-1):
#     str1+=str[x]
#     print(str1)

# lst = [1,2,3,"ab","cd"]
# for x in range(len(lst)-1,-1,-1):
#     print(lst[x],end = "")

# list1 = "hello"
# lst = ""
# for x in list1:
#     lst+=(f'_{x}')
# print(lst)

# list1 = ["h","e","l","l","o"]
# lst = ""
# for x in range(len(list1)-1,-1,-1):
#     lst+=(list1[x])
# print(lst)

# str ="SOMETHING"
# op = ""
# for i in str:
#     op+=(f"_{i}-")
# print(op)

# str ="SOMETHING"
# op = ""
# for i in str:
#     op+=(f"_{i}-")
# print(op)
    
# lst = [1,2,3,4,5,6,7,8]
# sum = 0
# for i in lst:
#     if(i%2 == 0):
#         sum+=i
# print(f"sum of all even numbers in a list is {sum}")

# num = [1,1,1,2,2,2,3,3,3,4,4,4]
# sum = 0
# for i in num:
#     sum+=i
# print(sum)

# sentence = "hello my name is cheruvukommu eshwar goud"
# word = sentence.split()
# count = len(word)
# print(f"no of words in this sentence is {count}")

# num = 10
# for i in range(2,num):
#     if(num%i == 0):
#         print("not a prime")
#         break
# else:
#     print("prime")

# for i in range(1,51):
#     for j in range(2,i):
#         if(i%j==0):
#             break
#     else:
#         print(i)

# n = int(input("enter a number :"))
# for i in range(2,n):
#     if(n%i != 0):
#         print("prime")
#         break
# else:
#     print("not a prime")


# for a in range(1,201):
#     for b in range(2,a):
#         if(a % b == 0):
#             break
#     else:
#         print("prime numbers from 1 to 200:",a)

# x = "hellhhg"
# for i in range(0,5):
#     print(x[i])

# a = "madam"
# b = ""
# for x in range(len(a)-1,-1,-1):
#     b+=a[x]
# print(b)
# if a==b:
#     print("palindrome")
# else:
#     print("not a palindrome")


# n = int(input("enter a number :"))
# a = 0
# b = 1
# print(a)
# print(b)
# for i in range(2,n):
#     c = a + b
#     a = b
#     b = c
#     print(c)




#### loops in set###



# cricketers = [
#     {
#         "name": "Virat Kohli",
#         "country": "India",
#         "role": "Batsman",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm medium"
#     },
#     {
#         "name": "Babar Azam",
#         "country": "Pakistan",
#         "role": "Batsman",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm offbreak"
#     },
#     {
#         "name": "Ben Stokes",
#         "country": "England",
#         "role": "All-rounder",
#         "batting_style": "Left-hand bat",
#         "bowling_style": "Right-arm fast-medium"
#     },
#     {
#         "name": "Steve Smith",
#         "country": "Australia",
#         "role": "Batsman",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm leg spin"
#     },
#     {
#         "name": "Rashid Khan",
#         "country": "Afghanistan",
#         "role": "Bowler",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm leg spin"
#     },
#     {
#         "name": "Kane Williamson",
#         "country": "New Zealand",
#         "role": "Batsman",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm offbreak"
#     },
#     {
#         "name": "Jasprit Bumrah",
#         "country": "India",
#         "role": "Bowler",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm fast"
#     },
#     {
#         "name": "Shakib Al Hasan",
#         "country": "Bangladesh",
#         "role": "All-rounder",
#         "batting_style": "Left-hand bat",
#         "bowling_style": "Slow left-arm orthodox"
#     },
#     {
#         "name": "David Warner",
#         "country": "Australia",
#         "role": "Batsman",
#         "batting_style": "Left-hand bat",
#         "bowling_style": "Right-arm leg spin"
#     },
#     {
#         "name": "Hardik Pandya",
#         "country": "India",
#         "role": "All-rounder",
#         "batting_style": "Right-hand bat",
#         "bowling_style": "Right-arm fast-medium"
#     }
# ]

# for i in cricketers:
#     print(i["name"])

# ecommerce_data = [
#     {
#         "order_id": "ORD1001",
#         "customer_name": "Amit Sharma",
#         "product": "Wireless Mouse",
#         "category": "Electronics",
#         "quantity": 2,
#         "price": 599.00,
#         "status": "Delivered"
#     },
#     {
#         "order_id": "ORD1002",
#         "customer_name": "Neha Kapoor",
#         "product": "Yoga Mat",
#         "category": "Fitness",
#         "quantity": 1,
#         "price": 999.00,
#         "status": "Shipped"
#     },
#     {
#         "order_id": "ORD1003",
#         "customer_name": "Rahul Mehta",
#         "product": "Bluetooth Headphones",
#         "category": "Electronics",
#         "quantity": 1,
#         "price": 1499.00,
#         "status": "Pending"
#     },
#     {
#         "order_id": "ORD1004",
#         "customer_name": "Sneha Reddy",
#         "product": "Cotton T-shirt",
#         "category": "Fashion",
#         "quantity": 3,
#         "price": 399.00,
#         "status": "Delivered"
#     },
#     {
#         "order_id": "ORD1005",
#         "customer_name": "Vikram Joshi",
#         "product": "Notebook Set",
#         "category": "Stationery",
#         "quantity": 5,
#         "price": 89.00,
#         "status": "Cancelled"
#     }
# ]


# for x in ecommerce_data:
#     if(x["price"]>250 and x["price"]<1000):
#         print(x)

# for x in ecommerce_data:
#     if(x["quantity"]==1):
#         print(x)


############### WHILE LOOP ###########

# bbday = True
# i = 1
# while(bbday and i<=5):
#     print("offers")
#     i+=1

# i = 1
# while(i<=20):
#     print(i)
#     i+=1

# i = 1
# while(i<=20):
#     if(i%2 ==0):
#         print(i)
#     i+=1


# islogin = True
# day = 1

# while(islogin and day<=30):
#     print(f"watching netflix - day{day}")
#     day+=1
# print("subscription expired,please renewal subscription")



# num = 54789
# while(num>0):
#     id = num%10  #---->without converting into string
#     print(id)
#     num = num//10

# num1 = 5
# num2 = 6
# print(f"{num1}{num2}")

# num = 254521
# num1 = num
# rev = 0
# while(num>0):
#     id = num%10
#     rev=rev*10+id
#     num=num//10
# print(rev)
# if(num1 == rev):
#     print("palindrome")
# else:
#     print("not a palindrome")

# num = 123456789
# rev = 0
# while(num > 0):
#     id = num%10
#     rev = rev*10+id
#     num = num//10
# print(rev)

# i = 0
# num = 12548
# sum = 0
# while(num>0):
#     sum+=num
#     print(sum)
# i+=1

# num = 12548
# sum1 = 0
# while num>0:
#     id=num%10
#     sum1=sum1+id
#     num=num//10
# print(sum1)

# num = 12548
# sum1 = 0
# while num>0:
#     id=num%10
#     sum1+=id**id
#     num=num//10
# print(sum1)

# num = 12548
# count = 0
# while num>0:
#     id=num%10
#     count+=1
#     num//=10
# print(count)

# num = 12548
# num1 = num
# num2 = num1
# len = 0 
# while(num>0):
#     id=num%10
#     len+=1
#     num = num//10
# sum = 0
# while(num1>0):
#     id=num1%10
#     sum+=id**len
#     num1=num1//10
# print(sum)
# if(sum == num2):
#     print("it is armstrong")
# else:
#     print("not an armstrong")


# num = 123456789
# num1 = str(num)
# for i in range(len(num1)-1,-1,-1):
#     print(num1[i])


#to reverse
# num = 795423
# while(num > 0):
#     ld=num%10
#     print(ld)
#     num = num//10
# print(num) 

#to reverse in one line
# num = 221816
# num2 = 0
# while(num > 0):
#     id = num%10
#     num2 = num2*10+id
#     num = num//10
# print(num2)

#to check palindrome or not
# num = 1222222221
# num1 = num
# rev = 0
# while(num > 0):
#     id = num%10
#     rev = rev*10+id
#     num = num//10
# if(num1 == rev):
#     print("it is palindrome")
# else:
#     print("not a palindrome")


#sum of nums
# num = 12548
# rev = 0
# while(num > 0):
#     id = num%10
#     rev = rev+id
#     num = num//10
#     print(rev)


# to add squares of numbers
# num = 12548
# rev = 0
# while(num > 0):
#     id = num%10
#     rev = rev+id**2
#     num = num//10
#     print(rev)


#to check len of num
# num = 123456789
# count = 0
# while(num > 0):
#     id = num%10
#     count=count+1
#     num = num//10
# print(count)


# check given no is armstrong or not
# num = 187
# num1 = num
# num2 = num1
# len = 0
# while(num > 0):
#     id = num % 10
#     len+=1
#     num = num // 10

# sum = 0
# while(num1 > 0):
#     id = num1 % 10
#     sum = sum+id ** len
#     num1 = num1 // 10

# if(num2 == sum):
#     print(f"{num2} is armstrong number")
# else:
#     print(f"{num2} is not an armstrong number")


############################ NESTED FOR LOOPS############################
# list = ["hello","some","python","java"]
# for i in list:
#     print(i)
#     for j in i:
#         print(j)

# list = ["hello","some","python","java"]
# for i in list:
#     rev = ""
#     for j in range(len(i)-1,-1,-1):
#         rev+=i[j]
#     print([rev])

# lst = [123,456,789,146,9801]
# rev1 = []
# for i in lst:
#     rev=0
#     while(i>0):
#         id=i%10
#         rev=rev*10+id
#         rev1+=rev
#         i//=10
#     print(rev)

# lst = [123, 456, 789, 146, 9801]
# for i in lst:
#     rev = 0
#     while(i > 0):
#         id = i % 10
#         rev = rev * 10 + id  
#         i //= 10
#     print(rev)

        








        












    





 










   







