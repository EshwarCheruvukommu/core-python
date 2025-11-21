# print("hello world")

# num1 = int(input("Enter the first number: ")) 
# num2 = int(input("Enter the second number: ")) 
# sum = num1 + num2 
# print("The sum of", num1, "and", num2, "is:", sum)

n=int(input("enter a number :"))
n1=n
n2=n1
count = 0
while(n>0):
    id=n%10
    count+=1
    n//=10
sum=0
while(n1>0):
    id=n1%10
    sum+=id**count
    n1//=10
if(n2 == sum):
    print(n2,"is an armstrong number")
else:
    print(n2,"is not an armstrong number")
