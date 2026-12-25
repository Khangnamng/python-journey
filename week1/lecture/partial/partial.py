def main():
    x = int(input("What is the value of x? "))
    if is_even(x):
        print(f"{x} is an even number.")
    else:
        print(f"{x} is an odd number.")

def is_even(num):
    return num % 2 == 0

main()