n=input("Enter a no.");
n1,n2=0,1
print("Fibo series",n1,n2,end=" ");
for i in range(2,int(n)):
    n3=n1+n2
    n1=n2
    n2=n3
    print(n3,end=" ");