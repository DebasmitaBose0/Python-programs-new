print("1. Check even or odd")
print("2. Greatest among 2 nos.")
ch=int(input("Enter choice:"))
if ch==1:
    num=int(input("Enter a no."))
    if num%2==0:
        print("Even no.")
    else:
        print("Odd no.")
elif ch==2:
    a=int(input("Enter 1st no."))
    b=int(input("Enter 2nd no."))
    if a>b:
        print("Greatest no.",a)
    elif b>a:
        print("Greatest no.",b)
    else:
        print("No nos are great here")
else:
    print("Invalid choice")