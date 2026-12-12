def factorial(n):
  f=1
  for i in range (n,0,-1) :
    f=f*i
  return f
n=int (input ("Enter Number to Find Factorial "))
factor=factorial(n)
print(f"Factorial = {factor}")
