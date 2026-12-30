from app.db import Base,engine,SessionLocal
from app.models import User
from app.security import hash_password
Base.metadata.create_all(engine)
db=SessionLocal()
if not db.query(User).filter_by(username="owner").first():
    db.add(User(username="owner",email="owner@novix.local",password_hash=hash_password("ChangeThisPassword123!"),display_name="مالك NOVIX",role="owner"))
    db.commit()
print("Owner seeded. Change the default password immediately.")
db.close()
