"""
main.py – Tests all CRUD operations for the Employee database.
"""

from employee import Employee
from employee_dao import EmployeeDAO


def separator(title: str):
    print(f"\n{'='*55}")
    print(f"  {title}")
    print('='*55)


def main():
    dao = EmployeeDAO()          

    separator("INSERT – Adding employees")

    employees_to_add = [
        Employee("Atai Satiev",  "UX Designer",  95_000, "2021-03-15"),
        Employee("Nurai Esenbekova",   "Product Manager",   110_000, "2019-07-01"),
        Employee("Beknazar Bolotov", "Software Engineer",        82_000, "2022-01-10"),
    ]

    for emp in employees_to_add:
        dao.insert(emp)
        print(f"  Inserted → {emp}")

    separator("GET BY ID – Fetching employee with id=2")

    emp = dao.get_by_id(2)
    if emp:
        print(f"  Found    → {emp}")
    else:
        print("  Not found.")

    # non-existent id
    missing = dao.get_by_id(999)
    print(f"  id=999   → {'Not found.' if missing is None else missing}")

    separator("GET ALL – Listing every employee")

    all_emps = dao.get_all()
    for e in all_emps:
        print(f"  {e}")

    separator("UPDATE – Promoting Alice (id=1)")

    alice = dao.get_by_id(1)
    print(f"  Before → {alice}")

    alice.position = "Senior Software Engineer"
    alice.salary   = 115_000
    success = dao.update(alice)
    print(f"  Update OK: {success}")
    print(f"  After  → {dao.get_by_id(1)}")


    separator("DELETE – Removing David (id=4)")

    deleted = dao.delete(4)
    print(f"  Delete OK: {deleted}")
    print(f"  id=4 now   → {dao.get_by_id(4) or 'Not found (deleted).'}")


    separator("FINAL STATE – Remaining employees")

    for e in dao.get_all():
        print(f"  {e}")

    print()


if __name__ == "__main__":
    main()
