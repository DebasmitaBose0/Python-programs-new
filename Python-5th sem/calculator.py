def add (a,b):
    return a+b
def sub (a,b):
    return a-b
def mul (a,b):
    return a*b
def div (a,b):
    return a/b
num1=float(input("enter first no"))
num2=float(input("enter second no"))
op=input("enter operator(+,-,*,/)")
switch={
    '+':add,
    '-':sub,
    '*':mul,
    '/':div

}
if op in switch:
    result=switch[op](num1,num2)
    print("The calculated result",result)
else:
    print("You have given an invalid operator")