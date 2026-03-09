def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def write_days(day, days):
        if day > days:
            print("Harvest time!")
            return
        print(f"Day {day}")
        write_days(day + 1, days)

    write_days(1, days)
ft_count_harvest_recursive()
