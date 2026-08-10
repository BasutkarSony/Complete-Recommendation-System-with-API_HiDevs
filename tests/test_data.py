import pytest

from data.database import SessionLocal
from data.repositories import (
    UserRepository,
    ContentRepository,
    SkillRepository,
    InteractionRepository,
)


@pytest.fixture
def db():
    session = SessionLocal()
    yield session
    session.close()


def test_users_exist(db):
    users = UserRepository(db).get_all_users()

    assert users is not None
    assert len(users) > 0


def test_content_exists(db):
    content = ContentRepository(db).get_all_content()

    assert content is not None
    assert len(content) > 0


def test_skills_exist(db):
    skills = SkillRepository(db).get_all_skills()

    assert skills is not None
    assert len(skills) > 0


def test_user_history(db):
    history = InteractionRepository(db).get_user_history(1)

    assert history is not None
    assert len(history) > 0