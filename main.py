import random

months = ["январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентября", "октябрь", "ноябрь", "декабрь",]

while True:
    no_or_yes = input("Вы хотите продолжить?: ")
    if no_or_yes == "нет":
        break

    print()

    length = len(months)
    print(length)

    print()

    for i in range(length):
        print(f"{i + 1}. {months[i]}")