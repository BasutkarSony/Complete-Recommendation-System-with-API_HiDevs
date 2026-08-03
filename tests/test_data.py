from data.database import SessionLocal
from data.repositories import (
    UserRepository,
    ContentRepository,
    SkillRepository,
    InteractionRepository,
)


db = SessionLocal()

print("Users:", len(UserRepository(db).get_all_users()))
print("Content:", len(ContentRepository(db).get_all_content()))
print("Skills:", len(SkillRepository(db).get_all_skills()))
print("User 1 History:", len(InteractionRepository(db).get_user_history(1)))

db.close()