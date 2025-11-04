while True:
    x = input().strip().lower()
    if x == 'q':
        break
    try:
        a = float(x) if x else float(input())
        b_in = input().strip().lower()
        if b_in == 'q':
            break
        b = float(b_in)
        op = input().strip().lower()
        if op == 'q':
            break
        if op == '+':
            print(a + b)
        elif op == '-':
            print(a - b)
        elif op == '*':
            print(a * b)
        elif op == '/':
            if b == 0:
                print("Error: division by zero")
            else:
                print(a / b)
        else:
            print("Error: unknown operation")
    except ValueError:
        print("Error: invalid input")
