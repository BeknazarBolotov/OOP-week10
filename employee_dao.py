"""
EmployeeDAO – Data Access Object for the employee table.
Handles all CRUD operations against the SQLite employee_db database.
"""

import sqlite3
from employee import Employee

DB_NAME = "employee_db.sqlite"


class EmployeeDAO:
    """
    Data Access Object for Employee records.

    Methods:
        insert(employee)   – Add a new employee row.
        get_by_id(id)      – Fetch one employee by primary key.
        get_all()          – Fetch every employee.
        update(employee)   – Overwrite an existing employee's fields.
        delete(id)         – Remove an employee by primary key.
    """

    def __init__(self, db_path: str = DB_NAME):
        self.db_path = db_path
        self._init_db()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _connect(self):
        """Return a new SQLite connection with Row factory enabled."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        """Create the employee table if it does not already exist."""
        ddl = """
        CREATE TABLE IF NOT EXISTS employee (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT    NOT NULL,
            position  TEXT    NOT NULL,
            salary    REAL    NOT NULL,
            hire_date TEXT    NOT NULL
        );
        """
        with self._connect() as conn:
            conn.execute(ddl)

    @staticmethod
    def _row_to_employee(row) -> Employee:
        """Convert a sqlite3.Row to an Employee object."""
        return Employee(
            id=row["id"],
            name=row["name"],
            position=row["position"],
            salary=row["salary"],
            hire_date=row["hire_date"],
        )

    # ------------------------------------------------------------------
    # CRUD operations
    # ------------------------------------------------------------------

    def insert(self, employee: Employee) -> Employee:
        """
        Insert a new employee into the database.

        Args:
            employee: Employee object (id field is ignored; DB assigns it).

        Returns:
            The same Employee object with its newly assigned id populated.
        """
        sql = """
        INSERT INTO employee (name, position, salary, hire_date)
        VALUES (?, ?, ?, ?)
        """
        with self._connect() as conn:
            cursor = conn.execute(
                sql,
                (employee.name, employee.position,
                 employee.salary, employee.hire_date)
            )
            employee.id = cursor.lastrowid
        return employee

    def get_by_id(self, id: int) -> Employee | None:
        """
        Retrieve a single employee by their primary key.

        Args:
            id: The integer primary key.

        Returns:
            An Employee object, or None if no match found.
        """
        sql = "SELECT * FROM employee WHERE id = ?"
        with self._connect() as conn:
            row = conn.execute(sql, (id,)).fetchone()
        return self._row_to_employee(row) if row else None

    def get_all(self) -> list[Employee]:
        """
        Retrieve all employees from the database.

        Returns:
            A list of Employee objects (empty list if table is empty).
        """
        sql = "SELECT * FROM employee ORDER BY id"
        with self._connect() as conn:
            rows = conn.execute(sql).fetchall()
        return [self._row_to_employee(r) for r in rows]

    def update(self, employee: Employee) -> bool:
        """
        Update an existing employee's fields.

        Args:
            employee: Employee object whose id must already exist in the DB.

        Returns:
            True if exactly one row was updated, False otherwise.
        """
        sql = """
        UPDATE employee
        SET name = ?, position = ?, salary = ?, hire_date = ?
        WHERE id = ?
        """
        with self._connect() as conn:
            cursor = conn.execute(
                sql,
                (employee.name, employee.position,
                 employee.salary, employee.hire_date, employee.id)
            )
        return cursor.rowcount == 1

    def delete(self, id: int) -> bool:
        """
        Delete an employee by primary key.

        Args:
            id: The integer primary key of the employee to remove.

        Returns:
            True if exactly one row was deleted, False otherwise.
        """
        sql = "DELETE FROM employee WHERE id = ?"
        with self._connect() as conn:
            cursor = conn.execute(sql, (id,))
        return cursor.rowcount == 1
