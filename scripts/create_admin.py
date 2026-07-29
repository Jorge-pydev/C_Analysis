from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import hash_password

db = SessionLocal()

email = "admin@example.com"
username = "admin"

existing = db.query(User).filter_by(email=email).first()

if existing:
    print("Admin ya existe:", existing.email)
else:
    admin = User(
        email=email,
        username=username,
        hashed_password=hash_password("admin1234"),
        is_admin=True
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    print("Admin creado:", admin.email)

db.close()

