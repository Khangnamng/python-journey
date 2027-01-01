def main():
    items = get_items()
    print_list(items)

def get_items():
    items = {}
    while True:
        try:
            item = input().strip().upper()
        except EOFError:
            print()
            break
        if item in items:
            items[item] += 1
        else:
            items[item] = 1
    return items
def print_list(items):
    for item in sorted(items):
        print(items[item], item)

main()