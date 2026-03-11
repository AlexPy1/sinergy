# worker.py - Модуль класса WORKER для Университета Синергия
class Worker:
    def __init__(self, fio="", position="", salary=0.0, year_hired=0):
        """Конструктор по умолчанию и с параметрами"""
        self.fio = fio
        self.position = position
        self.salary = salary
        self.year_hired = year_hired

    def set_fio(self, fio):
        """Изменение ФИО"""
        self.fio = fio

    def set_position(self, position):
        """Изменение должности"""
        self.position = position

    def set_salary(self, salary):
        """Изменение зарплаты"""
        self.salary = salary

    def set_year_hired(self, year):
        """Изменение года поступления"""
        self.year_hired = year

    def display(self):
        """Отображение данных работника"""
        print(f"ФИО: {self.fio}, Должность: {self.position}, "
              f"Зарплата: {self.salary:,.0f} руб., Год: {self.year_hired}")

    def get_fio(self):
        """Получить ФИО"""
        return self.fio

    def get_years_worked(self, current_year):
        """Рассчитать стаж"""
        return current_year - self.year_hired
