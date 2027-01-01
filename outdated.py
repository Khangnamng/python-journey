table = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
def main():
    while True:
        date = input("Date: ").strip()
        try:
            if "/" in date:
                month, day, year = date.split("/")
                month = int(month)
            else:
                month, day, year = date.split(" ")
                if "," not in day:
                    continue
                day = day.replace(",", "")
                month = table.index(month) + 1
            day = int(day)
            year = int(year)
            if 1 <= month <= 12 and 1 <= day <= 31:
                break
        except ValueError:
            pass
    print(f"{year}-{month:02}-{day:02}")
            


main()