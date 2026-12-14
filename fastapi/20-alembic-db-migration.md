# Alembic – Database Migrations

## 1. What is Alembic?

Alembic is a lightweight database migration tool used with SQLAlchemy.

It helps manage changes to database structures over time without manually dropping and recreating tables.

## 2. How Does Alembic Work?

Suppose we already have a `users` table and want to add a new column called `phone_number`.

Alembic helps us:
1. Detect changes in SQLAlchemy models.
2. Generate migration scripts.
3. Apply changes to the database using `upgrade`.
4. Reverse changes using `downgrade`.

## 3. Installation

Install Alembic:

```bash
pip install alembic
```

## 4. Initialize Alembic

Run:

```bash
alembic init alembic
```

This creates an `alembic` folder containing migration configuration and version scripts, along with an `alembic.ini` file.

## 5. Configuration

In `alembic.ini`, configure the database connection URL:

```ini
sqlalchemy.url = postgresql://username:password@localhost:5432/todo_db
```

In `alembic/env.py`, import the SQLAlchemy Base and models:

```python
from database import Base
import models

target_metadata = Base.metadata
```

This allows Alembic to compare our SQLAlchemy models with the existing database schema.

## 6. Add a Column to the Users Model

In `models.py`, add the new `phone_number` column:

```python
phone_number = Column(String, nullable=True)
```

Our users table now includes the new column.

## 7. Generate a Migration

Run:

```bash
alembic revision --autogenerate -m "Add phone number to users"
```

Alembic compares the SQLAlchemy models with the database and generates a migration script.

The script is created inside:

```text
alembic/
    versions/
        <revision_id>_add_phone_number_to_users.py
```

Review the generated migration before applying it.

## 8. Upgrade – Apply Migration

Run:

```bash
alembic upgrade head
```

This applies all pending migrations up to the latest version.

Our database now has the `phone_number` column in the `users` table.

## 9. Downgrade – Roll Back Migration

Run:

```bash
alembic downgrade -1
```

This rolls back the most recent migration.

In our example, it removes the `phone_number` column.

## 10. Useful Alembic Commands

| Command | Purpose |
|---|---|
| `alembic init alembic` | Initialize Alembic |
| `alembic revision --autogenerate -m "message"` | Generate a migration script |
| `alembic upgrade head` | Apply all pending migrations |
| `alembic downgrade -1` | Roll back one migration |
| `alembic history` | View migration history |
| `alembic current` | Show current database migration version |

## Key Takeaways

- Alembic manages database schema changes.
- `revision --autogenerate` generates migration scripts.
- `upgrade` applies database changes.
- `downgrade` reverses database changes.
- Migration scripts are stored in the `alembic/versions` folder.

**Documentation:** https://alembic.sqlalchemy.org/en/latest/