inter = input("Expression: ").strip()
x = int(inter.split()[0])
y = inter.split()[1]
z = int(inter.split()[2])

match y:
    case "+":
        print(round(x+z, 1))
    case "-":
        print(round(x-z, 1))
    case "*":
        print(round(x*z, 1))
    case "/":
        print(round(x/z, 1))
        if z == 0:
            print("Error: Division by zero is not allowed.")
    case _:
        print("Error: Invalid operator. Please use +, -, *, or /.")