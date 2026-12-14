#actual record that is inside a database table

from database import Base

from sqlalchemy import Column, ForeignKey, Integer, String, Boolean

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    first_name = Column(String)
    last_name = Column(String)  
    hashed_password = Column(String)  # Store the hashed password
    is_active = Column(Boolean, default=True)  # True for active users, False for inactive users
    role = Column(String, default="user")  # Default role is "user", can be "admin" for admin users
    phone_number = Column(String(length=20), nullable=True)  # New column for phone number, can be null

class Todos(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    priority = Column(Integer)
    complete = Column(Boolean, default=False)  # False for not completed, True for completed
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # Foreign key to the Users table (not enforced in this example)