# SQLite – Insert and Read Data

## 1. Open SQLite database

Open the terminal in your project directory and run:

```bash
sqlite3 todo.db
```

## 2. SQLite Mode Commands

Check the current output mode:

```sql
.mode
```

Display results in a table format:

```sql
.mode table
```

Display column names:

```sql
.headers on
```

Display available tables:

```sql
.tables
```

View the table structure:

```sql
.schema todos
```

## 3. Insert Data

Use `INSERT INTO` to add records to a table.

```sql
INSERT INTO todos(title, description, priority, complete)
VALUES ('Go to store', 'Pick up eggs', 4, False);
```

Insert multiple records:

```sql
INSERT INTO todos(title, description, priority, complete)
VALUES
('Buy groceries', 'Get milk and bread', 2, False),
('Read a book', 'Read 20 pages', 3, False);
```

## 4. Read Data

Use `SELECT` to retrieve records.

Read all columns and rows:

```sql
SELECT * FROM todos;
```

Read specific columns:

```sql
SELECT title, priority
FROM todos;
```

## 5. Exit SQLite

```sql
.quit
```

**Remember:**
- `INSERT INTO` – Adds records.
- `SELECT` – Reads records.
- `.tables` – Lists tables.
- `.schema` – Shows table structure.
- `.mode table` – Displays results in table format.
- `.headers on` – Displays column names.