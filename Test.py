'''def value(lst,target):
    if target in lst:
        print("Target value is present")
    else:
        print("Target value is not present")

value([1,2,3,4,5],4)


a=int(input("Enter the number:"))
f=1
for i in range(1,a+1):
    f=f*i
print("The factorial is:",f)


str="banana"
count=0
for i in str:
    if i=='a':
        count+=1
print("The number of occurence of character 'a' is:",count)
'''
'''
lst=[1,2,3,4,5,6,7,8,9,10]
sum=0
for i in lst:
    if i%2==0:
        sum=sum+i**2
print("Sum of square of even numbers are:",sum)
'''
def palindrome(a):
    if a==a[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")
str="malayalam"
palindrome(str)

palindrome("malayalam")  
