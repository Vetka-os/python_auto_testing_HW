import pytest
import uuid
from SubjectTable import SubjectTable

# Строка подключения с явным указанием драйвера psycopg2
DB_CONNECTION = "postgresql+psycopg2://postgres:12345@localhost:5432/QA"


@pytest.fixture(scope="session")
def db():
    """Одно подключение на всю сессию тестов."""
    return SubjectTable(DB_CONNECTION)


@pytest.fixture
def created_subject(db):
    """
    Создаёт предмет с уникальным названием перед тестом
    и гарантированно удаляет его после.
    """
    title = f"Test Subject {uuid.uuid4().hex[:8]}"
    subject_id = db.create(title)
    yield subject_id, title
    # Пост-условие: удаляем, если запись ещё существует
    if db.get_by_id(subject_id) is not None:
        db.delete(subject_id)


def test_create_subject(db, created_subject):
    """Тест: предмет успешно создан, поля соответствуют ожидаемым."""
    subject_id, title = created_subject
    row = db.get_by_id(subject_id)
    assert row is not None, "Предмет не найден после создания"
    assert row["subject_title"] == title


def test_update_subject(db, created_subject):
    """Тест: название предмета успешно изменено."""
    subject_id, _ = created_subject
    new_title = f"Updated Subject {uuid.uuid4().hex[:8]}"
    db.update_title(subject_id, new_title)
    row = db.get_by_id(subject_id)
    assert row is not None
    assert row["subject_title"] == new_title


def test_delete_subject(db, created_subject):
    """Тест: предмет удалён и больше не находится в БД."""
    subject_id, _ = created_subject
    db.delete(subject_id)
    row = db.get_by_id(subject_id)
    assert row is None, "Предмет всё ещё существует после удаления"
