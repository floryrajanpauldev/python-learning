# SQL Databases – PostgreSQL and MySQL

## 1. What is PostgreSQL?

PostgreSQL is a free, open-source relational database management system (RDBMS).

It stores data in tables consisting of rows and columns and uses SQL (Structured Query Language) to manage and retrieve data.

**Key features:**
- Supports relational tables and relationships.
- Supports primary keys and foreign keys.
- Supports complex SQL queries.
- Provides transactions and data integrity.
- Commonly used in backend applications and APIs.

Official documentation: https://www.postgresql.org/docs/

## 2. SQLite vs PostgreSQL

Both are relational databases, but they are designed for different use cases.

| Feature | SQLite | PostgreSQL |
|---|---|---|
| Database type | Embedded database | Database server |
| Installation | Usually included with macOS | Requires installation |
| Storage | Single database file | Database server manages storage |
| Setup | Very simple | Requires server configuration |
| Multiple users | Limited concurrent writes | Supports multiple concurrent users |
| Best for | Small applications, testing, local development | Larger applications and production systems |

**In our FastAPI project:**
- We initially used SQLite (`todo.db`).
- We will learn to connect PostgreSQL as our database server.

## 3. Install PostgreSQL on macOS

One way to install PostgreSQL on Mac is using Homebrew.

Check whether Homebrew is installed:

```bash
brew --version
```

Install PostgreSQL:

```bash
brew install postgresql@17
```

Start PostgreSQL:

```bash
brew services start postgresql@17
```

Check the version:

```bash
psql --version
```

Connect to PostgreSQL:

```bash
psql postgres
```

Exit:

```sql
\q
```

Official installation options: https://www.postgresql.org/download/macosx/

## 4. Install PostgreSQL on Windows

1. Visit https://www.postgresql.org/download/windows/
2. Download the PostgreSQL installer.
3. Run the installer.
4. Select PostgreSQL Server and pgAdmin.
5. Set a password for the database superuser (`postgres`).
6. Complete the installation.

**pgAdmin** is a graphical tool used to manage PostgreSQL databases.

## 5. Create a PostgreSQL Database

Connect to PostgreSQL using:

```bash
psql -U postgres
```

Create a database:

```sql
CREATE DATABASE todo_db;
```

List databases:

```sql
\l
```

Connect to the database:

```sql
\c todo_db
```

## 6. Create a Table in PostgreSQL

Create a users table:

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255),
    username VARCHAR(100),
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    inactive BOOLEAN DEFAULT FALSE
);
```

Create a todos table:

```sql
CREATE TABLE todos (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    priority INTEGER,
    complete BOOLEAN DEFAULT FALSE,
    owner INTEGER REFERENCES users(id)
);
```

The `owner` column is a foreign key referencing `users.id`.

## 7. Connect PostgreSQL to FastAPI

Install the required packages:

```bash
pip install sqlalchemy psycopg2-binary
```

- `sqlalchemy` – Python SQL toolkit and ORM.
- `psycopg2-binary` – PostgreSQL database driver.

Example database connection in `database.py`:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

SQLALCHEMY_DATABASE_URL = "postgresql://username:password@localhost:5432/todo_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

Base = declarative_base()
```

Connection URL format:

```text
postgresql://username:password@host:port/database_name
```

We will use this engine with our SQLAlchemy models and FastAPI application.

**Note:** Store database credentials in environment variables rather than hardcoding them in application code.

## 8. What is MySQL?

MySQL is another popular, free and open-source relational database management system.

Like PostgreSQL, it:
- Stores data in tables.
- Uses SQL to manage data.
- Supports primary keys and foreign keys.
- Can be connected to FastAPI using SQLAlchemy.

Official documentation: https://dev.mysql.com/doc/

## 9. Install MySQL on macOS

Using Homebrew:

```bash
brew install mysql
```

Start MySQL:

```bash
brew services start mysql
```

Check the version:

```bash
mysql --version
```

Connect to MySQL:

```bash
mysql -u root -p
```

Official installation guide: https://dev.mysql.com/doc/refman/8.4/en/macos-installation.html

## 10. Install MySQL on Windows

1. Visit https://dev.mysql.com/downloads/installer/
2. Download MySQL Installer.
3. Run the installer.
4. Select MySQL Server.
5. Configure the root password.
6. Complete the installation.

You can also install MySQL Workbench to manage databases using a graphical interface.

## 11. Create a MySQL Database and Tables

Create a database:

```sql
CREATE DATABASE todo_db;
```

Select the database:

```sql
USE todo_db;
```

Create a users table:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255),
    username VARCHAR(100),
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    inactive BOOLEAN DEFAULT FALSE
);
```

Create a todos table:

```sql
CREATE TABLE todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    priority INT,
    complete BOOLEAN DEFAULT FALSE,
    owner INT,
    FOREIGN KEY (owner) REFERENCES users(id)
);
```

## 12. Connect MySQL to FastAPI

Install the required packages:

```bash
pip install sqlalchemy pymysql
```

- `sqlalchemy` – Python SQL toolkit and ORM.
- `pymysql` – MySQL database driver.

Example database connection in `database.py`:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://username:password@localhost:3306/todo_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

Base = declarative_base()
```

Connection URL format:

```text
mysql+pymysql://username:password@host:port/database_name
```

We can use the same SQLAlchemy models and FastAPI CRUD routes with MySQL.

## 13. Quick Comparison

| Database | SQLAlchemy connection URL |
|---|---|
| SQLite | `sqlite:///./todo.db` |
| PostgreSQL | `postgresql://username:password@localhost:5432/todo_db` |
| MySQL | `mysql+pymysql://username:password@localhost:3306/todo_db` |

**Important:** SQLAlchemy lets us work with different relational databases using a similar Python ORM approach. We mainly change the database connection URL and install the appropriate database driver.

You can run queries directly through PostgreSQL:
`psql -h localhost -p 5432 -U postgres -d todo_db`


PostgreSQL:

`SQLALCHEMY_DATABASE_URL = os.environ.get("DATABASE_URL")
if not SQLALCHEMY_DATABASE_URL:
    raise RuntimeError("Set DATABASE_URL before starting the API.")`

