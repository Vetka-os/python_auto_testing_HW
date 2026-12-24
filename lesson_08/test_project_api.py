import faker
import pytest
from ProjectApi import Projects

# Вставьте в переменные ваши реальные данные для корректной работы тестов.
login = ""
password = ""
base_url = "https://ru.yougile.com/api-v2"

fake = faker.Faker()


@pytest.fixture(scope="session")
def project():
    # Авторизация выполняется здесь, а не при импорте файла
    return Projects(login, password, base_url)


# Генерация уникального названия
def make_unique_title():
    return f"{fake.catch_phrase()} {fake.uuid4()[:8]}"


def test_create_project_positive(project):
    title_project = make_unique_title()
    resp = project.create_project(title_project)

    # По документации успешное создание — 201
    assert resp.status_code == 201

    body = resp.json()
    assert "id" in body

    # Проверяем, что проект реально создался
    get_resp = project.get_project_by_id(body["id"])
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == title_project


def test_create_project_negative(project):
    # Передаём пустое название — обязательное поле title не заполнено
    resp = project.create_project("")

    assert resp.status_code == 400, (
        f"Ожидалась ошибка 400, получено {resp.status_code}: {resp.text}"
    )


def test_update_project_positive(project):
    # Сначала создаём проект
    title_project = make_unique_title()
    create_resp = project.create_project(title_project)
    assert create_resp.status_code == 201
    project_id = create_resp.json()["id"]

    # Обновляем название
    new_title_project = make_unique_title()
    update_resp = project.update_project(project_id, new_title_project)
    assert update_resp.status_code == 200
    assert update_resp.json()["id"] == project_id

    # Проверяем, что название изменилось
    get_resp = project.get_project_by_id(project_id)
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == new_title_project


def test_update_project_negative(project):
    # Несуществующий ID проекта
    incorrect_id = fake.uuid4()
    new_title_project = make_unique_title()

    resp = project.update_project(incorrect_id, new_title_project)

    # По документации для PUT /projects/{id}: 200, 404, 503
    assert resp.status_code == 404, (
        f"Ожидалась ошибка 404, получено {resp.status_code}: {resp.text}"
    )


def test_get_by_id_positive(project):
    # Создаём проект, чтобы было что получать
    title_project = make_unique_title()
    create_resp = project.create_project(title_project)
    assert create_resp.status_code == 201
    project_id = create_resp.json()["id"]

    get_resp = project.get_project_by_id(project_id)
    assert get_resp.status_code == 200

    body = get_resp.json()
    assert body["id"] == project_id
    assert body["title"] == title_project


def test_get_by_id_negative(project):
    # Несуществующий ID
    incorrect_id = fake.uuid4()

    resp = project.get_project_by_id(incorrect_id)

    assert resp.status_code == 404, (
        f"Ожидалась ошибка 404, получено {resp.status_code}: {resp.text}"
    )
