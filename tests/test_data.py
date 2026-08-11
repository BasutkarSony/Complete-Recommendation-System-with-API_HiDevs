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

    assert isinstance(users, list)
    assert len(users) > 0

    for user in users:
        assert user.id is not None
        assert user.name


def test_get_specific_user(db):
    user = UserRepository(db).get_user(1)

    assert user is not None
    assert user.id == 1
    assert user.name


def test_content_exists(db):
    content = ContentRepository(db).get_all_content()

    assert isinstance(content, list)
    assert len(content) > 0

    for item in content:
        assert item.id is not None
        assert item.title


def test_get_specific_content(db):
    content = ContentRepository(db).get_content(1)

    assert content is not None
    assert content.id == 1
    assert content.title


def test_skills_exist(db):
    skills = SkillRepository(db).get_all_skills()

    assert isinstance(skills, list)
    assert len(skills) > 0

    for skill in skills:
        assert skill.id is not None
        assert skill.name


def test_user_history(db):
    history = InteractionRepository(db).get_user_history(1)

    assert isinstance(history, list)
    assert len(history) > 0

    for interaction in history:
        assert interaction.user_id == 1
        assert interaction.content_id is not None


def test_user_skills(db):
    skills = SkillRepository(db).get_user_skills(1)

    assert isinstance(skills, list)
    assert len(skills) > 0

    for skill in skills:
        assert skill.user_id == 1
        assert skill.skill_id is not None


def test_content_by_skill(db):
    skills = SkillRepository(db).get_all_skills()

    assert len(skills) > 0

    content = ContentRepository(db).get_content_by_skill(
        skills[0].id
    )

    assert isinstance(content, list)


def test_missing_user_returns_none(db):
    user = UserRepository(db).get_user(99999)

    assert user is None


def test_missing_content_returns_none(db):
    content = ContentRepository(db).get_content(99999)

    assert content is None