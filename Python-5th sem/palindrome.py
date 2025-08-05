#Palindrome program 
num=int(input("Enter a no."))
org=num
rev=0
while num>0: # If the no. is not greater than 0 then we can't run the code
    dig=num%10 #extract the digits
    rev=rev*10+dig
    num=num//10
if org==rev:
        print("No. is palindrome")
else:
        print("No. is not palindrome")   
