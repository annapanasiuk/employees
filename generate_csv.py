import csv
import random
from datetime import date
from faker import Faker

fake = Faker(locale="uk_UA")

CSV_FILE = "employees.csv"

# Словники по батькові
MALE_PATRONYMICS = [
    "Іванович", "Петрович", "Олександрович", "Васильович", "Миколайович",
    "Сергійович", "Андрійович", "Григорович", "Степанович", "Юрійович",
    "Дмитрович", "Богданович", "Романович", "Артурович", "Олегович",
    "Тарасович", "Ярославович", "Федорович", "Семенович", "Леонідович"
]

FEMALE_PATRONYMICS = [
    "Іванівна", "Петрівна", "Олександрівна", "Василівна", "Миколаївна",
    "Сергіївна", "Андріївна", "Григорівна", "Степанівна", "Юріївна",
    "Дмитрівна", "Богданівна", "Романівна", "Артурівна", "Олегівна",
    "Тарасівна", "Ярославівна", "Федорівна", "Семенівна", "Леонідівна"
]


def random_birth_date() -> date:
    """Дата народження між 1938-01-01 та 2008-12-31."""
    start = date(1938, 1, 1)
    end = date(2008, 12, 31)
    # faker сам вміє генерувати випадкові дати у діапазоні
    return fake.date_between(start_date=start, end_date=end)


def generate_employee(sex: str) -> list[str]:
    """
    sex: 'жіноча' або 'чоловіча'
    Повертає один запис для CSV.
    """
    if sex == "жіноча":
        first_name = fake.first_name_female()
        patronymic = random.choice(FEMALE_PATRONYMICS)
    else:
        first_name = fake.first_name_male()
        patronymic = random.choice(MALE_PATRONYMICS)

    last_name = fake.last_name()
    birth = random_birth_date()
    birth_str = birth.strftime("%Y-%m-%d")

    job = fake.job()
    city = fake.city()
    address = fake.street_address()
    phone = fake.phone_number()
    email = fake.email()

    return [
        last_name,
        first_name,
        patronymic,
        sex,
        birth_str,
        job,
        city,
        address,
        phone,
        email,
    ]


def main():
    total = 500
    male_count = int(total * 0.6)   # 60% чоловіків
    female_count = total - male_count  # 40% жінок

    rows = []

    for _ in range(male_count):
        rows.append(generate_employee("чоловіча"))

    for _ in range(female_count):
        rows.append(generate_employee("жіноча"))

    # Перемішати, щоб порядок був довільний
    random.shuffle(rows)

    header = [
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
    ]

    # ; як розділювач, щоб зручно було відкривати в Excel/LibreOffice
    with open(CSV_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(header)
        writer.writerows(rows)

    print(f"Файл {CSV_FILE} успішно створено. Записів: {len(rows)}")


if __name__ == "__main__":
    main()
