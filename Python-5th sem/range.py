n=input("Enter the range")
n1=input("Enter the end range")
print("Odd nos in the range")
for i in range(int(n),int(n1)+1):
    if i%2!=0:
        print(i)