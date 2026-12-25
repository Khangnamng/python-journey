def main():
    time = input("What time is it? ").strip()
    convert(time)
def convert(time):
    hours, minutes = time.split(":")
    hours = int(hours)
    minutes = int(minutes)

    if hours < 7 or (hours == 7 and minutes <= 30):
        print("breakfast time")
    elif hours < 12 or (hours == 12 and minutes <= 0):
        print("lunch time")
    elif hours >= 18 and hours < 19 or (hours == 18 and minutes <= 0):
        print("dinner time")
    else:
        return 
main()