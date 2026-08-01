a = float(input("Enter the first Number : "))
b = float(input("Enter the second Number : "))
op = input("Enter the operator (+ , - ,* , / , % , ** ): ")

if op == '+':
    print(a+b)
elif op == '-':
    print(a-b)
elif op == '*':
    print(a*b)
elif op == '/':
    print(a/b)
elif op == '%':
    print(a%b)
elif op == '**':
    print(a**b)
else :
    print("INVALID OPERATION")