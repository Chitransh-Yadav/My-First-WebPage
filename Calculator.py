choice = int(input(print("Enter choice:\n1.Addition\n2.Difference\n3.Product\n4.Quotient\n5.Remainder")));
a=int(input ("Enter 1st Number"));
b=int(input ("Enter 2nd Number"));
match choice :
case 1:
  print(f"Sum of {a}+{b}={a+b}")
  break
case 2:
  print(f"Difference of {a}-{b}={a-b}")
  break
case 3:
  print(f"Product of {a}*{b}={a*b}")
  break
case 4:
  print(f"Quotient of {a}/{b}={a/b}")
  break
case 5:
  print(f"Remainder of {a}%{b}={a%b}")
  break
case _:
  print("Invalid Choice")
