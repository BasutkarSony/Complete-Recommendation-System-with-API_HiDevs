from data.database import Base, SessionLocal, engine
from data.models import (
    User,
    Content,
    Skill,
    UserSkill,
    ContentSkill,
    Interaction,
)


def seed_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # -----------------------------
        # Users
        # -----------------------------
        users = [
            User(name="Alice", interests="Python,AI"),
            User(name="Bob", interests="Java,Cloud"),
            User(name="Charlie", interests="Machine Learning"),
            User(name="David", interests="SQL,Databases"),
            User(name="Eva", interests="Web Development"),
            User(name="Frank", interests="Python,Data Science"),
            User(name="Grace", interests="AI,Deep Learning"),
            User(name="Henry", interests="Cloud,DevOps"),
            User(name="Ivy", interests="Frontend"),
            User(name="Jack", interests="Backend"),
        ]

        db.add_all(users)
        db.flush()

        # -----------------------------
        # Skills
        # -----------------------------
        skills = [
            Skill(name="Python"),
            Skill(name="Java"),
            Skill(name="SQL"),
            Skill(name="Machine Learning"),
            Skill(name="Data Structures"),
            Skill(name="Web Development"),
            Skill(name="Cloud"),
            Skill(name="Artificial Intelligence"),
        ]

        db.add_all(skills)
        db.flush()

        # -----------------------------
        # Content
        # -----------------------------
        contents = [
            Content(title="Python Basics", category="Programming", difficulty="Beginner", popularity=95),
            Content(title="Advanced Python", category="Programming", difficulty="Advanced", popularity=90),
            Content(title="Java Fundamentals", category="Programming", difficulty="Beginner", popularity=82),
            Content(title="SQL Essentials", category="Database", difficulty="Beginner", popularity=88),
            Content(title="Database Design", category="Database", difficulty="Intermediate", popularity=80),
            Content(title="Machine Learning Basics", category="AI", difficulty="Beginner", popularity=93),
            Content(title="Deep Learning", category="AI", difficulty="Advanced", popularity=86),
            Content(title="Recommendation Systems", category="AI", difficulty="Advanced", popularity=91),
            Content(title="Data Structures", category="Programming", difficulty="Intermediate", popularity=87),
            Content(title="Algorithms", category="Programming", difficulty="Intermediate", popularity=84),
            Content(title="HTML & CSS", category="Web", difficulty="Beginner", popularity=79),
            Content(title="JavaScript Basics", category="Web", difficulty="Beginner", popularity=90),
            Content(title="Flask Development", category="Backend", difficulty="Intermediate", popularity=88),
            Content(title="REST API Design", category="Backend", difficulty="Intermediate", popularity=92),
            Content(title="Docker Basics", category="DevOps", difficulty="Intermediate", popularity=83),
            Content(title="Git Essentials", category="Tools", difficulty="Beginner", popularity=94),
            Content(title="Cloud Fundamentals", category="Cloud", difficulty="Beginner", popularity=89),
            Content(title="AWS Basics", category="Cloud", difficulty="Intermediate", popularity=87),
            Content(title="Data Science Intro", category="AI", difficulty="Beginner", popularity=85),
            Content(title="FastAPI Development", category="Backend", difficulty="Intermediate", popularity=86),
        ]

        db.add_all(contents)
        db.flush()

        # -----------------------------
        # User Skills
        # -----------------------------
        user_skills = [
            UserSkill(user_id=1, skill_id=1, proficiency=5),
            UserSkill(user_id=1, skill_id=4, proficiency=4),
            UserSkill(user_id=2, skill_id=2, proficiency=5),
            UserSkill(user_id=3, skill_id=4, proficiency=5),
            UserSkill(user_id=4, skill_id=3, proficiency=5),
            UserSkill(user_id=5, skill_id=6, proficiency=4),
            UserSkill(user_id=6, skill_id=1, proficiency=5),
            UserSkill(user_id=7, skill_id=8, proficiency=5),
            UserSkill(user_id=8, skill_id=7, proficiency=4),
            UserSkill(user_id=9, skill_id=6, proficiency=5),
            UserSkill(user_id=10, skill_id=1, proficiency=3),
        ]

        db.add_all(user_skills)

        # -----------------------------
        # Content Skills
        # -----------------------------
        content_skills = [
            ContentSkill(content_id=1, skill_id=1),
            ContentSkill(content_id=2, skill_id=1),
            ContentSkill(content_id=3, skill_id=2),
            ContentSkill(content_id=4, skill_id=3),
            ContentSkill(content_id=6, skill_id=4),
            ContentSkill(content_id=7, skill_id=8),
            ContentSkill(content_id=8, skill_id=8),
            ContentSkill(content_id=9, skill_id=5),
            ContentSkill(content_id=13, skill_id=6),
            ContentSkill(content_id=17, skill_id=7),
        ]

        db.add_all(content_skills)

        # -----------------------------
        # Interactions
        # -----------------------------
        interactions = [
            Interaction(user_id=1, content_id=1, type="view", rating=5),
            Interaction(user_id=1, content_id=6, type="like", rating=5),
            Interaction(user_id=2, content_id=3, type="view", rating=4),
            Interaction(user_id=3, content_id=6, type="complete", rating=5),
            Interaction(user_id=4, content_id=4, type="like", rating=5),
            Interaction(user_id=5, content_id=11, type="view", rating=4),
            Interaction(user_id=6, content_id=2, type="complete", rating=5),
            Interaction(user_id=7, content_id=7, type="like", rating=5),
            Interaction(user_id=8, content_id=17, type="view", rating=4),
            Interaction(user_id=9, content_id=12, type="complete", rating=5),
            Interaction(user_id=10, content_id=16, type="view", rating=4),
        ]

        db.add_all(interactions)

        db.commit()

        print("Database seeded successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()