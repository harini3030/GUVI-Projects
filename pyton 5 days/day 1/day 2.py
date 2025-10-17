'''
n1=int(input("Enter the first value:"))
n2=int(input("Enter the second value:"))
op=input("Enter the operator:")
if op=='+':
    num=n1+n2
elif op=='-':
    if n1>n2:
        num=n1-n2
    else:
        num=n2-n1
elif op=='*':
    num=n1*n2
elif op=='/':
    num=n1/n2
else:
    print("There is no given operator function")
print("The final answer is :",num)
'''
'''
age=15
mark=76
if age>18:
    if mark>75:
        print("Eligible for the scholarship")
    else:
        print("Not eligible for the scholarship")
else:
    print("This age is not eligible")
'''

A=int(input("Enter A value:"))
B=int(input("Enter B value:"))
C=int(input("Enter C value:"))
if A>B:
    if A>C:
        print("A is max value")
    else:
        print("C is max value")
else:
    if B>C:
        print("B is max value")
    else:
        print("C is max value")
