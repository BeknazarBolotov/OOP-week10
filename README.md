# Employee Database — Python + SQLite CRUD App

A lightweight command-line application that manages employee records stored in a local SQLite database. It demonstrates full **CRUD** (Create, Read, Update, Delete) operations using a clean two-class design: an entity class (`Employee`) and a Data Access Object (`EmployeeDAO`).

---

## Project Structure

```
employee-db/
├── employee.py      # Employee entity class
├── employee_dao.py  # EmployeeDAO – all database operations
├── main.py          # Test driver (runs all CRUD ops)
├── employee_db.sqlite  # Created automatically on first run
└── README.md
```

---

## How to Run

**Prerequisites:** Python 3.10 or later (no third-party packages required — only the built-in `sqlite3` module is used).

```bash
# Clone / download the repo, then:
python main.py
```

The SQLite database file `employee_db.sqlite` is created automatically in the working directory.

---

## Class Documentation

### `Employee` (`employee.py`)

Represents a single employee record.

| Field | Type | Description |
|---|---|---|
| `id` | `int` | Primary key (assigned by the database) |
| `name` | `str` | Full name |
| `position` | `str` | Job title |
| `salary` | `float` | Annual salary |
| `hire_date` | `str` | Hire date in `YYYY-MM-DD` format |

All fields are exposed via `@property` getters and setters. `__str__` returns a human-readable summary.

**Constructor:**
```python
Employee(name, position, salary, hire_date, id=None)
```

---

### `EmployeeDAO` (`employee_dao.py`)

Handles all database interactions. Instantiate once; the constructor creates the table if it doesn't exist.

```python
dao = EmployeeDAO()                 # uses employee_db.sqlite
dao = EmployeeDAO("my_other.db")    # custom path
```

| Method | Signature | Description |
|---|---|---|
| `insert` | `insert(employee: Employee) → Employee` | Inserts a new row; populates `employee.id` from the DB. |
| `get_by_id` | `get_by_id(id: int) → Employee \| None` | Returns one employee or `None`. |
| `get_all` | `get_all() → list[Employee]` | Returns all employees ordered by id. |
| `update` | `update(employee: Employee) → bool` | Updates name/position/salary/hire_date; returns `True` on success. |
| `delete` | `delete(id: int) → bool` | Deletes by id; returns `True` on success. |

---

## Sample Run Output

```
=======================================================
  INSERT – Adding employees
=======================================================
  Inserted → Employee(id=1, name='Alice Johnson', position='Software Engineer', salary=95000.00, hire_date='2021-03-15')
  Inserted → Employee(id=2, name='Bob Martinez', position='Product Manager', salary=110000.00, hire_date='2019-07-01')
  Inserted → Employee(id=3, name='Carol Williams', position='UX Designer', salary=82000.00, hire_date='2022-01-10')
  Inserted → Employee(id=4, name='David Lee', position='Data Analyst', salary=78500.00, hire_date='2023-06-20')

=======================================================
  GET BY ID – Fetching employee with id=2
=======================================================
  Found    → Employee(id=2, name='Bob Martinez', position='Product Manager', salary=110000.00, hire_date='2019-07-01')
  id=999   → Not found.

=======================================================
  GET ALL – Listing every employee
=======================================================
  Employee(id=1, name='Alice Johnson', position='Software Engineer', salary=95000.00, hire_date='2021-03-15')
  Employee(id=2, name='Bob Martinez', position='Product Manager', salary=110000.00, hire_date='2019-07-01')
  Employee(id=3, name='Carol Williams', position='UX Designer', salary=82000.00, hire_date='2022-01-10')
  Employee(id=4, name='David Lee', position='Data Analyst', salary=78500.00, hire_date='2023-06-20')

=======================================================
  UPDATE – Promoting Alice (id=1)
=======================================================
  Before → Employee(id=1, name='Alice Johnson', position='Software Engineer', salary=95000.00, hire_date='2021-03-15')
  Update OK: True
  After  → Employee(id=1, name='Alice Johnson', position='Senior Software Engineer', salary=115000.00, hire_date='2021-03-15')

=======================================================
  DELETE – Removing David (id=4)
=======================================================
  Delete OK: True
  id=4 now   → Not found (deleted).

=======================================================
  FINAL STATE – Remaining employees
=======================================================
  Employee(id=1, name='Alice Johnson', position='Senior Software Engineer', salary=115000.00, hire_date='2021-03-15')
  Employee(id=2, name='Bob Martinez', position='Product Manager', salary=110000.00, hire_date='2019-07-01')
  Employee(id=3, name='Carol Williams', position='UX Designer', salary=82000.00, hire_date='2022-01-10')
```

---

## Database Schema

```sql
CREATE TABLE IF NOT EXISTS employee (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL,
    position  TEXT    NOT NULL,
    salary    REAL    NOT NULL,
    hire_date TEXT    NOT NULL
);
```

---

## Design Notes

- **No third-party dependencies** — only Python's built-in `sqlite3`.
- **Context managers** (`with conn`) ensure every connection is committed and closed automatically.
- **`sqlite3.Row` factory** allows column access by name, keeping DAO code readable.
- **Parameterised queries** (`?` placeholders) protect against SQL injection.
