# SQLAlchemy – One-to-Many Relationship

## 1. What is a One-to-Many Relationship?

A one-to-many relationship means:

- One user can have many Todo records.
- Each Todo record belongs to only one user.
- A Todo cannot belong to multiple users.

## 2. Database Tables

**Users table**

| Column | Description |
|---|---|
| id | Primary key |
| email | User email |
| username | User name |
| first_name | First name |
| last_name | Last name |
| inactive | User status |

**Todos table**

| Column | Description |
|---|---|
| id | Primary key |
| title | Todo title |
| description | Todo description |
| priority | Todo priority |
| complete | Completion status |
| owner | Foreign key referencing the Users table |

## 3. Foreign Key (FK)

A foreign key is a link between two tables.

In our example:

- `users.id` is the primary key.
- `todos.owner` is the foreign key.
- `todos.owner` references `users.id`.

The Users table does not need a foreign key for this relationship.

## 4. Example

Suppose we have two users:

**Users table**

| id | username |
|---|---|
| 1 | John |
| 2 | Mary |

**Todos table**

| id | title | owner |
|---|---|---|
| 1 | Buy groceries | 1 |
| 2 | Read a book | 1 |
| 3 | Pay bills | 2 |
| 4 | Clean the house | 2 |

- John (user ID 1) owns Todo records 1 and 2.
- Mary (user ID 2) owns Todo records 3 and 4.

## 5. Retrieve Todos Using the Foreign Key

Get all Todo records belonging to user ID 1:

```sql
SELECT * FROM todos
WHERE owner = 1;
```

Get all Todo records belonging to user ID 2:

```sql
SELECT * FROM todos
WHERE owner = 2;
```

Each query returns only the Todo records associated with that user.

## 6. API Request

In our Todo API, each authenticated user's ID will be used to identify the owner of their Todo records.

This allows the application to retrieve and manage Todo records belonging to the correct user.

**Key Takeaways**

- One user can have many Todo records.
- Each Todo belongs to one user.
- A foreign key connects the two tables.
- `todos.owner` references `users.id`.
- The foreign key helps maintain the relationship between users and their Todo records.