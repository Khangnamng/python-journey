def main():
    camel = input("camelCase: ").strip()
    print("snake_case: ", end="")
    snake_case(camel)


def snake_case(name):
    for c in name:
        if c.isupper():
            print("_" + c.lower(), end="")
        else:
            print(c, end="")
    print()


main()