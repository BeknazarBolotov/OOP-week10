"""
cli.py – Интерактивное меню для управления сотрудниками через терминал.
"""

from employee import Employee
from employee_dao import EmployeeDAO

dao = EmployeeDAO()


def separator():
    print("\n" + "─" * 45)


def show_menu():
    separator()
    print("       БАЗА ДАННЫХ СОТРУДНИКОВ")
    separator()
    print("  1. Показать всех сотрудников")
    print("  2. Найти сотрудника по ID")
    print("  3. Добавить сотрудника")
    print("  4. Редактировать сотрудника")
    print("  5. Удалить сотрудника")
    print("  0. Выход")
    separator()


def show_all():
    employees = dao.get_all()
    if not employees:
        print("\n  Список сотрудников пуст.")
        return
    print(f"\n  {'ID':<5} {'Имя':<20} {'Должность':<22} {'Зарплата':<12} {'Дата найма'}")
    print("  " + "─" * 75)
    for e in employees:
        print(f"  {e.id:<5} {e.name:<20} {e.position:<22} {e.salary:<12.2f} {e.hire_date}")


def find_by_id():
    try:
        id = int(input("\n  Введите ID сотрудника: "))
        emp = dao.get_by_id(id)
        if emp:
            print(f"\n  Найден: {emp}")
        else:
            print(f"\n  Сотрудник с ID={id} не найден.")
    except ValueError:
        print("\n  Ошибка: введите числовой ID.")


def add_employee():
    print("\n  --- Добавление нового сотрудника ---")
    name      = input("  Имя:            ").strip()
    position  = input("  Должность:      ").strip()
    try:
        salary = float(input("  Зарплата:       ").strip())
    except ValueError:
        print("\n  Ошибка: зарплата должна быть числом.")
        return
    hire_date = input("  Дата найма (ГГГГ-ММ-ДД): ").strip()

    emp = Employee(name, position, salary, hire_date)
    dao.insert(emp)
    print(f"\n  ✓ Сотрудник добавлен с ID={emp.id}.")


def edit_employee():
    try:
        id = int(input("\n  Введите ID сотрудника для редактирования: "))
    except ValueError:
        print("\n  Ошибка: введите числовой ID.")
        return

    emp = dao.get_by_id(id)
    if not emp:
        print(f"\n  Сотрудник с ID={id} не найден.")
        return

    print(f"\n  Текущие данные: {emp}")
    print("  (Оставьте поле пустым, чтобы не менять)\n")

    name = input(f"  Имя [{emp.name}]: ").strip()
    position = input(f"  Должность [{emp.position}]: ").strip()
    salary_str = input(f"  Зарплата [{emp.salary}]: ").strip()
    hire_date = input(f"  Дата найма [{emp.hire_date}]: ").strip()

    if name:
        emp.name = name
    if position:
        emp.position = position
    if salary_str:
        try:
            emp.salary = float(salary_str)
        except ValueError:
            print("\n  Ошибка: зарплата должна быть числом. Изменения не сохранены.")
            return
    if hire_date:
        emp.hire_date = hire_date

    dao.update(emp)
    print(f"\n  ✓ Данные обновлены: {emp}")


def delete_employee():
    try:
        id = int(input("\n  Введите ID сотрудника для удаления: "))
    except ValueError:
        print("\n  Ошибка: введите числовой ID.")
        return

    emp = dao.get_by_id(id)
    if not emp:
        print(f"\n  Сотрудник с ID={id} не найден.")
        return

    confirm = input(f"\n  Удалить «{emp.name}»? (да/нет): ").strip().lower()
    if confirm == "да":
        dao.delete(id)
        print(f"\n  ✓ Сотрудник «{emp.name}» удалён.")
    else:
        print("\n  Отменено.")


def main():
    print("\n  Добро пожаловать в систему управления сотрудниками!")
    while True:
        show_menu()
        choice = input("  Выберите действие: ").strip()

        if choice == "1":
            show_all()
        elif choice == "2":
            find_by_id()
        elif choice == "3":
            add_employee()
        elif choice == "4":
            edit_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "0":
            print("\n  До свидания!\n")
            break
        else:
            print("\n  Неверный выбор. Введите цифру от 0 до 5.")


if __name__ == "__main__":
    main()
