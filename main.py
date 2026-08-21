# Calculator
some Calculations
a = float(input("First:"))
b = float(input("Second:"))
op = input("Operator (+,-,*,/): ")

if op == "+": print(a+b)
elif op == "-": print(a-b)
elif op == "*": print(a*b)
elif op == "/": print("Error" if b==0 else a/b)
else: print("Invalid")



