#Code to Creater a Fibonacci Series
nterms = int(input("How Many Terms You Want?\n=> "))
n1, n2 = 0, 1
count = 0
if nterms <= 0:
  print("Please Enter a Positive   Integer")
elif nterms == 1:
  print("Fibonacci Sequence upto", nterms, ":")
  print(n1)
else:
  print("\nFibonacci Sequence:")
  while count < nterms:
    print(n1)
    nth = n1 + n2
    n1 = n2
    n2 = nth
    count += 1
print("\nFibonacci Sequence Completed")