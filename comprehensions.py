# to perform operation by iterating every element in list/tuple/set/dictionary
# data = ['eshwar','goud','cher','kommu']
# op = [len(i) for i in data] #basic symtax:- [operation/expression iteration]
# print(op)

# list1 = [1,2,3]
# op=[i*3 for i in list1]  #---->multiplying with 3
# print(op)

# op = [x for x in range(5,11)]  #-->creating a list of numbers
# print(op)

# op = [x**2 for x in range(10,21)]   #--->creating a list of squares
# print(op)

# list1 = ["hi","hello","some","python"]
# op = [x.upper() for x in list1]    #-------> convering lower to upper
# print(op)

# list = ["hi","HELLO","eshwar","GOUD"]
# def con(i):
#     if(i==i.upper()):
#         k=i.lower()
#         return k
#     else:
#         k=i.upper()         #-------->converting uppert to lower, lowert to upper
#         return k
# op = [con(i) for i in list]
# print(op)

# list1 = ["python","java","html"]
# def reverse(a):
#     revr=""
#     for i in range(len(a)-1,-1,-1):
#         revr+=a[i]
#     return revr
# op = [reverse(a) for a in list1] 
# # print(op)
# op = [reverse(a) for a in list1 if(len(a)>5)]  -------------->filtration process
# print(op)

# list1 = ["hello"]
# op=[x[::-1] for x in list1]
# print(op)

#[expression itertion filteration]
# 1.iteration           # 1.iteration
# 2.filteration         # 2.expression by filtration
# 3.expression


# list1 = [12,8,6,22,4,24,44,66]
# op = [x-3 for x in list1 if (x%2==0)]   #filterating
# print(op)

# list1 = [12,8,6,22,4,24,44,66,1,3,5,7]
# op = [x for x in list1 if (x%2==0)]   #filterating
# print(op)

# def Armstrong(a):
#     num1 = a
#     num2 = a
#     len = 0
#     while(num1>0):
#         id=num1%10
#         len+=1
#         num1//=10
    
#     sum = 0
#     while(num2>0):
#         id=num2%10
#         sum+=id**len
#         num2//=10

#     if(sum == a):
#         return a
# op = [Armstrong(a) for a in range(1000) if Armstrong(a) is not None]
# print(op)

# def neon(a):
#     sum = 0
#     sqr = a**2
#     while(sqr>0):
#         id=sqr%10
#         sum+=id
#         sqr//=10
#     if(sum == a):
#      return a
# op=[neon(a) for a in range(1000) if neon(a) is not None]
# print(op)


# def sunny(a):
#     n = a+1
#     sqrt = n**0.5
#     if(sqrt == int(sqrt)):
#         return a
# op=[sunny(a) for a in range(10000) if sunny(a) is not None]
# print(op)

# def persqr(a):
#     sqrt=int(a**0.5)
#     if(sqrt**2 == a):
#         return a
# op = [persqr(a) for a in range(1000) if persqr(a) is not None]
# print(op)-












## PRIME NUMBERS
# lst = [1,2,3,4,5,6,7,8,9]
# def prime(a):
#     count = 0
#     for i in range(1,a+1):   
#         if(a%i==0):
#             count+=1
#     if(count==2):
#         return a
# op = [prime(a) for a in lst if prime(a) is not None]
# print(op)


# def prime(a):
#     count = 0
#     for i in range(1,a+1):   
#         if(a%i==0):
#             count+=1
#     if(count==2):
#         return a
# op = [prime(a) for a in range(1,101) if prime(a) is not None]   --->from 1 to 100
# print(op)

# def armstrong(a):
#     num1 = a
#     num2 = a
#     count = 0
#     while(num1>0):
#         id=num1%10
#         count+=1
#         num1//=10
#     sum = 0
#     while(num2>0):
#         id=num2%10
#         sum+=id**count
#         num2//=10

#     if(sum == a):
#         print(a)
# op = [armstrong(a) for a in range(1,500) if armstrong(a) is not None]

# def pernum(a):
#     sum = 0
#     for i in range(1,a):
#         if(a%i==0):
#             sum+=i
#     if(sum == a):
#         print(a)
# op = [pernum(a) for a in range(1,1000) if pernum(a) is not None]
# print(op)

# def persqr(a):
#     sqr = int(a**0.5)
#     if(sqr**2 == a):
#         print(a)
# op = [persqr(a) for a in range(1,1000) if persqr(a) is not None]

# def neon(a):
#     sqr = a**2
#     sum = 0
#     while(sqr>0):
#         id=sqr%10
#         sum+=id
#         sqr//=10
#     if(sum == a):
#         return a
# op = [neon(a) for a in range(1,1000) if neon(a) is not None]
# print(op)

# def sunny(a):
#     num = a+1
#     sqr = num**0.5
#     if(sqr == int(sqr)):
#         return a
# op = [sunny(a) for a in range(1,1000) if sunny(a) is not None ]
# print(op)

#create list of first five armstrong numbers, perfect numbers,perfect 
# squares,neon numbers and sunny numbers.

# lst = ["hi","HELLO"]
# def case(a):
#     if a == a.upper():
#         k = a.lower()
#         return k
#     else:
#         k = a.upper()
#         return k
# op = [case(a) for a in lst]
# print(op)

# lst = ["rawhse","duog"]
# def rev(a):
#     reva = ""
#     for i in range(len(a)-1,-1,-1):
#         reva+=a[i]
#     return reva
# op = [rev(a) for a in lst]
# print(op)

#############################################################
# comprehensions in tuple
# def prime(a):
#     count = 0
#     for i in range(1,a+1):   
#         if(a%i==0):
#             count+=1
#     if(count==2):
#         return a
# op = tuple(prime(a) for a in range(1,101) if prime(a) is not None)   #--->from 1 to 100
# print(op)

# a  = "strqa"
# op = tuple(i for i in a)
# print(op)

# op = list((a,a**2) for a in range(1,6))
# print(op)


# str = "tuple comprehensions"
# def vow(a):
#     vowels = ['a','e','i','o','u']
#     if(a in vowels):
#         return a
# op = tuple(vow(a) for a in str if vow(a))   #---> vowels
# print(op)

# op = {x for x in str if x in "aeiouAEIOU"}
# print(op)

######## dictionaries ########
# str = "s1":"something"
# op = {x:x for x  in str}    #--->it will give x:g it removes duplicates and takes latest value
# print(op)

# str = {"s1":"something"}
# op = {x:str[x] for x  in str}    
# print(op)

# str = "something"
# op = {x:x for x  in str}   #--->it will give same key and same value
# print(op)

# list = ["js","html","css","python","react"]
# op = {x:list[x] for x in range (len(list))}
# print(op)

# dict = {"s1":"kiran","s2":"nandini"}
# op = {f"{x}:{dict[x]}-10000 coders" for x in dict}
# print(op)

# dict = {"s1":"kiran","s2":"nandini"}
# op = {x:dict[x]+"10000 coders" for x in dict}
# print(op)









 