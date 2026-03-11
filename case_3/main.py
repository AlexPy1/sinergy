# main.py - Основная программа для Университета Синергия
from worker import Worker


def main():
    workers = []  # Динамический список
    current_year = 2026

    # Ввод количества работников
    n = int(input("Введите количество работников: "))

    # Ввод данных работников
    for i in range(n):
        print(f"\nРаботник {i + 1}:")
        fio = input("ФИО: ").strip()
        position = input("Должность: ").strip()
        salary = float(input("Зарплата: "))
        year = int(input("Год поступления: "))

        worker = Worker(fio, position, salary, year)
        workers.append(worker)

    # Ввод критерия стажа
    min_stazh = int(input("\nВведите минимальный стаж (лет): "))

    # Поиск работников со стажем
    print(f"\nРаботники со стажем > {min_stazh} лет:")
    found = False

    for worker in workers:
        stazh = worker.get_years_worked(current_year)
        if stazh > min_stazh:
            print(f"{worker.get_fio()} (стаж: {stazh} лет)")
            worker.display()
            found = True

    if not found:
        print("Таких работников нет.")


if __name__ == "__main__":
    main()
