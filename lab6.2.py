City = input("Введите название городов: ").split(" ")
f = tuple(i for i in City if i != "Самара")
print(*f)

