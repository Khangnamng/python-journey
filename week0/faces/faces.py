def main():
    words = input()
    print(convert(words))
def convert(text):
    converted = text.replace(":)", "🙂").replace(":(", "🙁")
    return converted

main()
