n=int(input("Enter number "))
k,rev=n,0
while n>0 :
  i=n
  rev=rev*10+i%10
  n=int(n/10)
  
if k==rev:
  print (f"{k} is Palindrome" )
else :
  print(f"{k} is Not Palindrome ")
