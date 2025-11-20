from database import SessionLocal, Base, engine
from models import User
from passlib.context import CryptContext

# Initialize Passlib CryptContext for bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Open database session
db = SessionLocal()

# Users to insert
users = [
    {"username": "siva", "password": "password123"},
    {"username": "hari", "password": "hari456"}
]

for u in users:
    username = u["username"]
    password = u["password"]

    # Ensure password is at most 72 bytes (bcrypt limit)
    pw_bytes = password.encode("utf-8")[:72]
    pw_safe = pw_bytes.decode("utf-8", errors="ignore")

    # Hash password
    hashed_pw = pwd_context.hash(pw_safe)

    print(f"Hashing password for {username}: {password} (len={len(pw_bytes)} bytes)")
    print(f"Hashed: {hashed_pw}\n")

    # Create User object and add to session
    user = User(username=username, password=hashed_pw)
    db.add(user)

# Commit and close session
db.commit()
db.close()

print("Users inserted successfully into AWS RDS.")
