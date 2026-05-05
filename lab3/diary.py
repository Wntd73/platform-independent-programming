from pathlib import Path
from datetime import datetime
import json


# папка для файла
data_folder = Path("data")

# создаем папку, если ее нет
if not data_folder.exists():
	data_folder.mkdir()

# файл с заметками
notes_file = data_folder / "notes.json"

# создаем файл, если его нет
if not notes_file.exists():
	file = open(notes_file, "w", encoding="utf-8")
	json.dump([], file, ensure_ascii=False, indent=4)
	file.close()


def load_notes():
	# загрузка заметок из файла
	file = open(notes_file, "r", encoding="utf-8")
	notes = json.load(file)
	file.close()

	return notes


def save_notes(notes):
	# сохранение заметок в файл
	file = open(notes_file, "w", encoding="utf-8")
	json.dump(notes, file, ensure_ascii=False, indent=4)
	file.close()


def create_note():
	# создание новой заметки
	print("\n--- Создание новой заметки ---")

	title = input("Введите заголовок заметки: ")
	text = input("Введите текст заметки: ")

	now = datetime.now()
	date_time = now.strftime("%d.%m.%Y %H:%M")

	note = {
		"title": title,
		"text": text,
		"date_time": date_time
	}

	notes = load_notes()
	notes.append(note)
	save_notes(notes)

	print("\nЗаметка успешно сохранена!")


def show_all_notes():
	# вывод всех заметок
	print("\n--- Все заметки ---")

	notes = load_notes()

	if len(notes) == 0:
		print("Заметок пока нет.")
		return

	number = 1

	for note in notes:
		print("\n==============================")
		print("Заметка №", number)
		print("Дата:", note["date_time"])
		print("Заголовок:", note["title"])
		print("Текст:", note["text"])
		print("==============================")

		number = number + 1

	print("\nКоличество заметок:", len(notes))


def find_note_by_date():
	# поиск заметок по дате
	print("\n--- Поиск заметки по дате ---")

	search_date = input("Введите дату (ДД.ММ.ГГГГ): ")

	try:
		datetime.strptime(search_date, "%d.%m.%Y")
	except ValueError:
		print("Ошибка: дата должна быть в формате ДД.ММ.ГГГГ.")
		return

	notes = load_notes()
	found = False
	number = 1

	for note in notes:
		note_date = note["date_time"][:10]

		if note_date == search_date:
			print("\n==============================")
			print("Заметка №", number)
			print("Дата:", note["date_time"])
			print("Заголовок:", note["title"])
			print("Текст:", note["text"])
			print("==============================")

			found = True

		number = number + 1

	if not found:
		print("Заметок за эту дату не найдено.")


def show_menu():
	# главное меню
	print("\n========================================")
	print("          ДНЕВНИК ЗАМЕТОК")
	print("========================================")

	print("\nВыберите действие:")
	print("1. Создать новую заметку")
	print("2. Показать все заметки")
	print("3. Найти заметку по дате")
	print("4. Выход")


# запуск программы
while True:
    show_menu()

    choice = input("\nВаш выбор: ")

    if choice == "1":
        create_note()
    elif choice == "2":
        show_all_notes()
    elif choice == "3":
        find_note_by_date()
    elif choice == "4":
        print("\nВыход из программы.")
        break
    else:
        print("\nОшибка: выберите пункт меню от 1 до 4.")
