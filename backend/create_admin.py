from getpass import getpass
from sqlmodel import Session

from database import engine, create_db_and_tables
from models import Admin
from auth import hash_password

create_db_and_tables()

email = input("Admin email: ")
password = getpass("Admin password: ")

with Session(engine) as session:
    admin = Admin(email=email, hashed_password=hash_password(password))
    session.add(admin)
    session.commit()
    print(f"Admin {email} created.")