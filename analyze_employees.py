import csv
from datetime import date, datetime
from collections import defaultdict

import matplotlib.pyplot as plt

CSV_FILE = "employees.csv"


def calculate_age(birth_str: str) -> int:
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

    print("Ok")  # файл прочитано

    # 1) Кількість чоловіків і жінок
    gender_counts = defaultdict(int)

    # 2) Кількість у кожній віковій категорії
    age_counts = defaultdict(int)

    # 3) Стать у кожній віковій категорії
    gender_by_age = {
        "younger_18": defaultdict(int),
        "18-45": defaultdict(int),
        "45-70": defaultdict(int),
        "older_70": defaultdict(int),
    }

    for emp in employees:
        sex = emp["Стать"]
        age = calculate_age(emp["Дата народження"])
        group = get_age_group(age)

        gender_counts[sex] += 1
        age_counts[group] += 1
        gender_by_age[group][sex] += 1

    # --- Вивід у консоль ---

    print("\nКількість співробітників за статтю:")
    for sex, count in gender_counts.items():
        print(f"{sex}: {count}")

    print("\nКількість співробітників за віковими категоріями:")
    labels_ua = {
        "younger_18": "менше 18",
        "18-45": "18–45",
        "45-70": "45–70",
        "older_70": "старше 70",
    }
    for group, count in age_counts.items():
        print(f"{labels_ua[group]}: {count}")

    print("\nКількість співробітників за статтю в кожній віковій категорії:")
    for group, gdict in gender_by_age.items():
        print(labels_ua[group] + ":")
        for sex, count in gdict.items():
            print(f"  {sex}: {count}")

    # --- Діаграми ---

    # 1) Стать
    plt.figure()
    plt.bar(list(gender_counts.keys()), list(gender_counts.values()))
    plt.title("Розподіл співробітників за статтю")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")
    plt.tight_layout()

    # 2) Вікові категорії
    plt.figure()
    groups_order = ["younger_18", "18-45", "45-70", "older_70"]
    counts = [age_counts[g] for g in groups_order]
    labels = [labels_ua[g] for g in groups_order]
    plt.bar(labels, counts)
    plt.title("Розподіл співробітників за віком")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.tight_layout()

    # 3) Стать у кожній віковій категорії (груповані стовпчики)
    plt.figure()
    x = range(len(groups_order))
    male = [gender_by_age[g]["чоловіча"] for g in groups_order]
    female = [gender_by_age[g]["жіноча"] for g in groups_order]
    width = 0.35

    x_male = [i - width / 2 for i in x]
    x_female = [i + width / 2 for i in x]

    plt.bar(x_male, male, width, label="чоловіча")
    plt.bar(x_female, female, width, label="жіноча")

    plt.xticks(list(x), labels)
    plt.title("Стать у кожній віковій категорії")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.legend()
    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
