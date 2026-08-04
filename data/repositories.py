from data.models import (
    User,
    Content,
    Skill,
    UserSkill,
    ContentSkill,
    Interaction,
)


class UserRepository:
    def __init__(self, db):
        self.db = db

    def get_user(self, user_id):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_all_users(self):
        return self.db.query(User).all()


class ContentRepository:
    def __init__(self, db):
        self.db = db

    def get_content(self, content_id):
        return self.db.query(Content).filter(Content.id == content_id).first()

    def get_all_content(self):
        return self.db.query(Content).all()

    def get_content_by_skill(self, skill_id):
        return (
            self.db.query(Content)
            .join(ContentSkill)
            .filter(ContentSkill.skill_id == skill_id)
            .all()
        )


class SkillRepository:
    def __init__(self, db):
        self.db = db

    def get_all_skills(self):
        return self.db.query(Skill).all()

    def get_user_skills(self, user_id):
        return (
            self.db.query(UserSkill)
            .filter(UserSkill.user_id == user_id)
            .all()
        )


class InteractionRepository:
    def __init__(self, db):
        self.db = db

    def get_user_history(self, user_id):
        return (
            self.db.query(Interaction)
            .filter(Interaction.user_id == user_id)
            .all()
        )

    def record_interaction(
        self,
        user_id,
        content_id,
        interaction_type,
        rating,
    ):
        # Check if interaction already exists
        interaction = (
            self.db.query(Interaction)
            .filter(
                Interaction.user_id == user_id,
                Interaction.content_id == content_id
            )
            .first()
        )

        if interaction:
            interaction.type = interaction_type
            interaction.rating = rating
        else:
            interaction = Interaction(
                user_id=user_id,
                content_id=content_id,
                type=interaction_type,
                rating=rating,
            )
            self.db.add(interaction)

        self.db.commit()
        self.db.refresh(interaction)

        return interaction