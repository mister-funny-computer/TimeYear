import random

Time_year = ["январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентября", "октябрь", "ноябрь", "декабрь",]
while Time_year  :
    no_or_yes = input("Вы хотите продолжить?: ")
    if no_or_yes == "нет":
        break
    print(Time_year)
    for book in Time_year:
        print(book)
    length = len(Time_year)
    print(length)

    for i in range(length):
        print(f"{i + 1}. {Time_year[i]}")