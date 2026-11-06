def count_days(current, total):
    if current > total:
        print("Harvest time!")
        return
    print("Day", current)
    count_days(current + 1, total)


def ft_count_harvest_recursive():
    days = int(input("Days until last harvest: "))
    count_days(1, days)
