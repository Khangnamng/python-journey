def main():
    name = input("Input: ").strip()
    output(name)
    print(name[0:1])

def output(name) :
    result = ""
    for i in name:
        if i.lower() not in "aeiou":
            result += i
    print("Output:", result)

main()