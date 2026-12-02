from selenium import webdriver

# Для обхода проверки безопасности Chrome
from selenium.webdriver.chrome.options import Options

# Предварительные шаги
# Создано два аккаунта на https://gitflic.ru/.
# Для запуска теста подставьте куки и URL из двух ваших реальных аккаунтов
# на https://gitflic.ru/
# Токены в переменных ниже являются тестовыми и могли устареть.


def test_session_storage_auth():

    chrome_options = Options()
    # Отключаем функции безопасного просмотра
    chrome_options.add_argument("--disable-features=SafeBrowsing")

    driver = webdriver.Chrome(options=chrome_options)

    # Откройте страницу https://gitflic.ru/.
    driver.get("https://gitflic.ru/")

    # Подставьте ваши реальные токены и URL пользователей в переменные ниже.
    token_cookie_1 = "MDQ1YTZlYTEtODliYi00NDkzLWEyNmQtMjdjYmUyMWFhODE1"
    url_user_1 = "https://gitflic.ru/user/testlogin"

    token_cookie_2 = "OTAyOTliMGUtODNmNS00Y2U5LTkyODEtZjU2N2M2MDNkMjli"
    url_user_2 = "https://gitflic.ru/user/too_test"

    # Установите cookie пользователя 1.
    driver.add_cookie(
        {
            "name": "SESSION",
            "value": token_cookie_1,
            "domain": "gitflic.ru",
        }
    )

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 1.
    driver.get(url_user_1)

    # Сохраните текущий URL.
    user1_url = driver.current_url

    # Разлогиньтесь (очистите куки).
    driver.delete_all_cookies()
    driver.refresh()

    # Установите cookie пользователя 2.
    driver.add_cookie(
        {
            "name": "SESSION",
            "value": token_cookie_2,
            "domain": "gitflic.ru",
        }
    )

    # Обновите страницу.
    driver.refresh()

    # Перейдите на страницу пользователя 2.
    driver.get(url_user_2)

    # Сохраните текущий URL.
    user2_url = driver.current_url

    # Проверьте, что URL для пользователя 1 и пользователя 2 различаются.
    assert user1_url != user2_url, "URL для пользователя 1 и пользователя 2 совпадают"

    driver.quit()
