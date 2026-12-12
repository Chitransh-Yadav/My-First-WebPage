def fibonacci(limit):
  a,b=0,1
  print(f"{a} , {b},", end=' ')
  c=a+b
  while c<=limit :
    print(f"{c},",end =' ')
    a=b
    b=c
    c=a+b
limit=(int(input ("Enter Limit for Fibonacci ")))
fibonacci(limit)
