def main():
    x = get_fraction()
    print(percent(x))

def get_fraction():
    while True:
        text = input("Fraction: ").strip()
        try:
            x, y = text.split("/")
            x = int(x)
            y = int(y)
            if x > y:
                continue
            return x / y
        except (ValueError, ZeroDivisionError):
            pass
def percent(fraction):
    p = round(fraction*100)
    if p <= 1: return "E"
    elif p >= 99: return "F"
    else: return f"{p}%"

main()