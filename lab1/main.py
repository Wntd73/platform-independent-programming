CURRENT_YEAR = 2026

print("*" * 40)
print("*" + "            Личная визитка            "+ "*")
print("*" * 40)

# Ввод данных 
name = input("Введите ваше имя: ")
surname = input("Введите вашу фамилию: ")
birth_year = int(input("Введите год рождения: "))
height = float(input("Введите ваш рост (см): "))
# Вычисления
age = CURRENT_YEAR - birth_year

# Вывод визитки
print()
print("*" * 40)
print("*" + "            ВАША ВИЗИТКА            " + "*")
print("*" * 40)

print(f"* {'Имя: ' + name}     *")
print(f"* {'Фамилия: ' + surname}     *")
print(f"* {'Год рождения: ' + str(birth_year)}     *")
print(f"* {'Возраст: ' + str(age) + ' года'}     *")
print(f"* {'Рост: ' + str(height) + ' см'}     *")

print("*" * 40)