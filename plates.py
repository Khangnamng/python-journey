def main():
    plate = input("Plate: ").strip()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if first_requirement(s) and second_requirement(s) and third_requirement(s) and fourth_requirement(s): return True
    else: return False

def first_requirement(s):
    if len(s) < 2: return False
    else: return True
def second_requirement(s):
    if s[0:2].isalpha() == True and len(s) <=6 and len(s) >= 2: return True
    else: return False
def third_requirement(s):
    if s.isalnum() == True: return True
    else: return False
def fourth_requirement(s):
    seen_digit = False
    for i in s:
        if i.isdigit():
            if not seen_digit and i == "0":
                return False
            seen_digit = True
        elif seen_digit:
            return False
    return True
        



main()