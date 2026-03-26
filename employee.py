"""
Employee Entity Class
Represents an employee record with fields matching the database schema.
"""


class Employee:
    """
    Represents an employee in the system.

    Attributes:
        id (int): Unique identifier (auto-assigned by DB).
        name (str): Full name of the employee.
        position (str): Job title / position.
        salary (float): Annual salary.
        hire_date (str): Date of hire in YYYY-MM-DD format.
    """

    def __init__(self, name: str, position: str, salary: float,
                 hire_date: str, id: int = None):
        self._id = id
        self._name = name
        self._position = position
        self._salary = salary
        self._hire_date = hire_date

    # --- Getters ---
    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def position(self) -> str:
        return self._position

    @property
    def salary(self) -> float:
        return self._salary

    @property
    def hire_date(self) -> str:
        return self._hire_date

    # --- Setters ---
    @id.setter
    def id(self, value: int):
        self._id = value

    @name.setter
    def name(self, value: str):
        self._name = value

    @position.setter
    def position(self, value: str):
        self._position = value

    @salary.setter
    def salary(self, value: float):
        self._salary = value

    @hire_date.setter
    def hire_date(self, value: str):
        self._hire_date = value

    def __str__(self) -> str:
        return (f"Employee(id={self._id}, name='{self._name}', "
                f"position='{self._position}', salary={self._salary:.2f}, "
                f"hire_date='{self._hire_date}')")
