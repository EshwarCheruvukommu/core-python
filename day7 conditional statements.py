# statements which executes based on a specific condition, 
# then it can be called as conditional statements
# these are the decision making purpose
# we have multiple types in conditional statements

# #--> simple if : statements executes whenever condition is true only
# #--> if-else : whenever we want to execute one more statement as a 
# alternate if true statement doesnt execute for running false we can use
#  false
# #--> nested-if : 
# #--> elif
# #--> terinary operator
 ### if####
# a = 10
# b = 16

# if(a+b!=26):
#     print("hi")
# else:
#     print("hie")

# virat_no = True
# sachin_no = False 
# rohit_no = True
# if(virat_no):
#     print("yes,i acn call to virat")
# if(sachin_no):
#     print("yes")

####if-else:   ###
# a = 10
# b = 20
# if(a>b):
#     print("True")
# else:
#     print("false")

#even or odd
# num = 10                    ----->first approach
# if (num%2 == 0):
#     print("even")
# else:
#     print("odd")

# num = 10
# if(num & 1==0):#------>second approach
#     print("Even")
# else:
#     print("odd")

# num = 12501289
# cnvrt = str(num)
# seq = [0,2,4,6,8]
# if(cnvrt[-1] in seq): ---->third approach
#     print("true")
# else:
#     print("False")

# num = "12501289"
# seq = [0,2,4,6,8]
# if(int(num[5]) in seq):
#     print("even")
# else:
#     print("odd")

##########"nested if"########
# if(condition):
#     if(condition):
#         print()
#     else:
#         print()
# else:
#     print()

# num = int(input("enter a number: "))
# if(num>=0):
#     print("you have entered positive number")
#     if(num%2 ==0):
#         print("num is even")
#     else:
#         print("num is odd")
# else:
#     print("You have entered negative number,please enter positive number")

# is_login = True
# user_role = "rest-owner"
# if(is_login):
#     if(user_role == 'user'):
#         print("access user app")
#     elif(user_role == 'rest-owner'):
#         print("access rest-owner app")
#     elif(user_role == 'delivery partner'):
#         print("access 'deliver partner app")
# else:
#     print("please login")

# Rank = int(input("Enter rank :"))
# if(Rank<10000):
#     print("seat in JNTUH")
# elif(Rank<25000):
#     print("seat in mallareddy")
# elif(Rank<50000):
#     print("seat in vignan")
# elif(Rank>50000):
#     print("seat in local ")
# else:
#     print("join degree college")

# per = int(input("Enter percentage :"))
# if(per>90 ):
#     print("A grade")
# elif(per>80):
#     print("B grade")
# elif(per>70):
#     print("C grade")
# elif(per>60):
#     print("D grade")
# else:
#     print("Fail")

# #######atm simulator#########
# balance = int(input("enter balance amount :"))
# withdraw_amount = int(input("enter withdraw amount :"))
# if(withdraw_amount>=balance):
#     print("insufficient balance")
# if(withdraw_amount<=balance):
#     print("sufficient balance")
# if(withdraw_amount %100 ==0):
#     print("withdraw successful")
# else:
#     print("withdrawl amount should be multiple of 100")

# ## user skills ##
# user_knowns = input("Enter skills :")
# if(user_knowns == "Front end"):
#     print("user can become front end developer")
# elif(user_knowns == "Back end"):
#     print("user can become backend developer")
# elif(user_knowns == "database"):
#     print("user can become database developer")
# elif(user_knowns == "front end,back end,database"):
#     print("user can become full stack developer")
# elif(user_knowns == "don't know anything"):
#     print("go and learn skills")

# ala = str(input("enter an alphabet :"))
# ascii_value = ord(ala)
# if('A'<ala<'Z'):
#     print(ala,"is upper case")
#     convrt = ascii_value+33
#     print(chr(convrt))
# elif('a'<ala<'z'):
#     print(ala, "is lowercase")
#     convrt=ascii_value-31
#     print(chr(convrt))
# else:
#     print("invalid alphavet")


# num = -1
# if(num>0):
#     if(num%2==0):
#         print(num,"is positive and even")
#     else:
#         print(num,"is positive and odd")
# else:
#     print(num,"is negative")

# age = 22
# print("major" if age>=18 else "minor")

# def add(a, b):
#  return a + b 
# print(add(3, 5))

# def greetings(*names):
    # print(f"Hello, {names}")
# greetings("Madhav", "Rishabh", "Visakha")

