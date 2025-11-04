a = float(input())
b = float(input())
op = input().strip()
if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    print("Error: division by zero" if b == 0 else a / b)
else:
    print("Error: unknown operation")
