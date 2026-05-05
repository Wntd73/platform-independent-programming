from pathlib import Path
from datetime import datetime


# папка для файла
data_folder = Path("data")

# создаем папку, если ее нет
if not data_folder.exists():
	data_folder.mkdir()

# файл журнала
journal_file = data_folder / "journal.txt"

# создаем файл, если его нет
if not journal_file.exists():
	file = open(journal_file, "w", encoding="utf-8")
	file.close()


def input_date():
	# ввод даты с проверкой
	while True:
		date_text = input("Введите дату (ГГГГ-ММ-ДД): ")

		try:
			datetime.strptime(date_text, "%Y-%m-%d")
			return date_text
		except ValueError:
			print("Ошибка: дата должна быть в формате ГГГГ-ММ-ДД.")


def input_rating():
	# ввод оценки с проверкой
	while True:
		rating_text = input("Введите оценку (1-10): ")

		try:
			rating = int(rating_text)

			if rating >= 1 and rating <= 10:
				return rating
			else:
				print("Ошибка: оценка должна быть от 1 до 10.")

		except ValueError:
			print("Ошибка: оценка должна быть целым числом.")


def add_record():
	# добавление записи
	print("\n--- Добавление новой записи ---")

	date_text = input_date()
	observation = input("Введите текст наблюдения: ")
	rating = input_rating()

	file = open(journal_file, "a", encoding="utf-8")
	file.write(f"{date_text} | {rating} | {observation}\n")
	file.close()

	print("\nЗапись успешно добавлена!")


def read_records():
	# чтение записей из файла
	records = []

	file = open(journal_file, "r", encoding="utf-8")

	for line in file:
		line = line.strip()

		if line != "":
			parts = line.split(" | ")

			if len(parts) == 3:
				date_text = parts[0]
				rating = int(parts[1])
				observation = parts[2]

				records.append([date_text, rating, observation])

	file.close()

	return records


def show_records():
	# вывод всех записей
	print("\n--- Все записи ---")

	records = read_records()

	if not records:
		print("Журнал пуст.")
		return

	print("+------------+-------+--------------------------------+")
	print("|    Дата    | Оценка |             Текст              |")
	print("+------------+-------+--------------------------------+")

	for record in records:
		date_text = record[0]
		rating = str(record[1])
		observation = record[2]

		# если текст длинный, обрезаем
		if len(observation) > 30:
			observation = observation[:30]

		# делаем ячейку даты
		date_cell = " " + date_text + " "

		# делаем ячейку оценки
		if len(rating) == 1:
			rating_cell = "   " + rating + "   "
		else:
			rating_cell = "  " + rating + "   "

		# делаем ячейку текста
		text_cell = observation

		while len(text_cell) < 32:
			text_cell = text_cell + " "

		print("|" + date_cell + "|" + rating_cell + "|" + text_cell + "|")

	print("+------------+-------+--------------------------------+")

	total_count = len(records)
	sum_rating = 0

	# считаем сумму оценок
	for record in records:
		sum_rating = sum_rating + record[1]

	average_rating = sum_rating / total_count

	print("\nСтатистика:")
	print("Всего записей:", total_count)
	print("Средняя оценка:", round(average_rating, 2))


def clear_journal():
	# очистка файла
	file = open(journal_file, "w", encoding="utf-8")
	file.close()
	print("\nЖурнал успешно очищен!")

def show_menu():
	# главное меню
	print("\n========================================")
	print("        ЖУРНАЛ НАБЛЮДЕНИЙ")
	print("========================================")

	print("\nВыберите действие:")
	print("1. Добавить запись")
	print("2. Показать все записи")
	print("3. Очистить журнал")
	print("4. Выход")

while True:
    show_menu()

    choice = input("\nВаш выбор: ")

    if choice == "1":
        add_record()
    elif choice == "2":
        show_records()
    elif choice == "3":
        clear_journal()
    elif choice == "4":
        print("\nВыход из программы.")
        break
    else:
        print("\nОшибка: выберите пункт меню от 1 до 4.")

