n=int(input("Enter a no."))
print("1. Sum of even nos")
print("2. Sum of odd nos")
ch=int(input("Enter your choice:"))
i=1
sum=0
if ch==1:
    while i<=n:
        if i%2==0:
            sum=sum+i
        i=i+1
    print("Sum of even nos",sum)
elif ch==2:
    while i<=n:
        if i%2!=0:
            sum=sum+i
        i=i+1
    print("Sum of odd nos",sum)
else:
    print("Invalid choice")