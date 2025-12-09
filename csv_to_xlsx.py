import csv
from datetime import date, datetime

from openpyxl import Workbook

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"


def calculate_age(birth_str: str) -> int:
    """Рахує повні роки за датою народження."""
    birth = datetime.strptime(birth_str, "%Y-%m-%d").date()
    today = date.today()
    years = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        years -= 1
    return years


def get_age_group(age: int) -> str:
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 45 < age <= 70:
        return "45-70"
    else:
        return "older_70"


def main():
    try:
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            employees = list(reader)
    except FileNotFoundError:
        print("Помилка: файл CSV не знайдено.")
        return
    except Exception as e:
        print("Помилка при відкритті CSV файлу:", e)
        return

    wb = Workbook()
    ws_all = wb.active
    ws_all.title = "all"
    ws_young = wb.create_sheet("younger_18")
    ws_18_45 = wb.create_sheet("18-45")
    ws_45_70 = wb.create_sheet("45-70")
    ws_old = wb.create_sheet("older_70")

    # Заголовки для аркушів з віком
    short_header = ["№", "Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]
    for ws in (ws_young, ws_18_45, ws_45_70, ws_old):
        ws.append(short_header)

    # Заголовок для all – всі поля + вік
    all_header = [
        "№",
        "Прізвище",
        "Ім'я",
        "По батькові",
        "Стать",
        "Дата народження",
        "Посада",
        "Місто проживання",
        "Адреса проживання",
        "Телефон",
        "Email",
        "Вік",
    ]
    ws_all.append(all_header)

    # Лічильники рядків для кожного аркуша
    counters = {
        "younger_18": 1,
        "18-45": 1,
        "45-70": 1,
        "older_70": 1,
    }

    for idx, emp in enumerate(employees, start=1):
        age = calculate_age(emp["Дата народження"])
        group = get_age_group(age)

        # Запис на "all"
        ws_all.append([
            idx,
            emp["Прізвище"],
            emp["Ім'я"],
            emp["По батькові"],
            emp["Стать"],
            emp["Дата народження"],
            emp["Посада"],
            emp["Місто проживання"],
            emp["Адреса проживання"],
            emp["Телефон"],
            emp["Email"],
            age,
        ])

        # Запис у відповідну вікову групу (коротка форма)
        row_num = counters[group] + 1  # +1 бо перший рядок – заголовки
        counters[group] += 1

        row = [
            counters[group],              # № у межах аркуша
            emp["Прізвище"],
            emp["Ім'я"],
            emp["По батькові"],
            emp["Дата народження"],
            age,
        ]

        if group == "younger_18":
            ws_young.append(row)
        elif group == "18-45":
            ws_18_45.append(row)
        elif group == "45-70":
            ws_45_70.append(row)
        else:
            ws_old.append(row)

    try:
        wb.save(XLSX_FILE)
        print("Ok")  # успішне завершення
    except Exception as e:
        print("Помилка: неможливо створити XLSX файл.")
        print(e)


if __name__ == "__main__":
    main()
