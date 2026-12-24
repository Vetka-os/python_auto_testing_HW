import requests


class Projects:
    def __init__(self, login, password, base_url, company_name=None):
        self.login = login
        self.password = password
        self.url = base_url.rstrip("/")

        # Получаем ID компании один раз
        self.company_id = self._get_company_id(company_name)

        # Получаем API-ключ один раз
        self.api_key = self._get_api_key()

        # Заголовки для всех запросов
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    # Получаем id компании
    def _get_company_id(self, name_company=None):
        body = {
            "login": self.login,
            "password": self.password,
        }
        if name_company:
            body["name"] = name_company

        resp = requests.post(f"{self.url}/auth/companies", json=body)
        content = resp.json()["content"]

        if name_company:
            for company in content:
                if company["name"] == name_company:
                    return company["id"]

        return content[0]["id"]

    # Получаем ключ api
    def _get_api_key(self):
        body = {
            "login": self.login,
            "password": self.password,
            "companyId": self.company_id,
        }

        # Сначала пробуем взять уже существующий неудалённый ключ
        resp_existing = requests.post(f"{self.url}/auth/keys/get", json=body)
        if resp_existing.status_code == 200:
            for item in resp_existing.json():
                if not item.get("deleted") and item.get("companyId") == self.company_id:
                    return item["key"]

        # Если существующего нет — создаём новый
        resp = requests.post(f"{self.url}/auth/keys", json=body)
        if resp.status_code != 201 or "key" not in resp.json():
            raise RuntimeError(f"Не удалось получить ключ: {resp.status_code} {resp.text}")

        return resp.json()["key"]

    # Получаем проект по id
    def get_project_by_id(self, id_project):
        return requests.get(
            f"{self.url}/projects/{id_project}",
            headers=self.headers,
        )

    # Создаем новый проект
    def create_project(self, name_project, users=None):
        body = {"title": name_project}
        if users:
            body["users"] = users

        return requests.post(
            f"{self.url}/projects",
            headers=self.headers,
            json=body,
        )

    # Обновляем проект
    def update_project(self, id_project, new_name_project):
        body = {"title": new_name_project}
        return requests.put(
            f"{self.url}/projects/{id_project}",
            headers=self.headers,
            json=body,
        )
