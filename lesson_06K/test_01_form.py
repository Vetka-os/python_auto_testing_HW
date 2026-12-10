from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_fill_form_without_zip_code():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)

    # 1) Откройте страницу: https://bonigarcia.dev/selenium-webdriver-java/data-types.html в браузере Edge.
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    # 2) Заполните форму значениями:

    # First name: Иван
    first_name_input = wait.until(
        EC.presence_of_element_located((By.NAME, "first-name"))
    )
    first_name_input.clear()
    first_name_input.send_keys("Иван")
    # Last name: Петров
    last_name_input = wait.until(EC.presence_of_element_located((By.NAME, "last-name")))
    last_name_input.clear()
    last_name_input.send_keys("Петров")
    # Address: Ленина, 55-3
    address_input = wait.until(EC.presence_of_element_located((By.NAME, "address")))
    address_input.clear()
    address_input.send_keys("Ленина, 55-3")
    # Email: test@skypro.com
    email_input = wait.until(EC.presence_of_element_located((By.NAME, "e-mail")))
    email_input.clear()
    email_input.send_keys("test@skypro.com")
    # Phone number: +7985899998787
    phone_input = wait.until(EC.presence_of_element_located((By.NAME, "phone")))
    phone_input.clear()
    phone_input.send_keys("+7985899998787")
    # Zip code: *оставить пустым
    zip_code_input = wait.until(EC.presence_of_element_located((By.NAME, "zip-code")))
    zip_code_input.clear()  # Оставляем пустым
    # City: Москва
    city_input = wait.until(EC.presence_of_element_located((By.NAME, "city")))
    city_input.clear()
    city_input.send_keys("Москва")
    # Country: Россия
    country_input = wait.until(EC.presence_of_element_located((By.NAME, "country")))
    country_input.clear()
    country_input.send_keys("Россия")
    # Job position: QA
    job_position_input = wait.until(
        EC.presence_of_element_located((By.NAME, "job-position"))
    )
    job_position_input.clear()
    job_position_input.send_keys("QA")
    # Company: SkyPro
    company_input = wait.until(EC.presence_of_element_located((By.NAME, "company")))
    company_input.clear()
    company_input.send_keys("SkyPro")

    # 3) Нажмите кнопку Submit.
    submit_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )
    submit_button.click()

    # 4) Проверьте (assert), что поле Zip code подсвечено красным.
    zip_code_input = wait.until(EC.presence_of_element_located((By.ID, "zip-code")))
    zip_code_border_color = zip_code_input.value_of_css_property("border-color")
    assert (
        zip_code_border_color == "rgb(245, 194, 199)"
    ), "Поле zip code должно быть выделено красным цветом"

    # 5) Проверьте (assert), что остальные поля подсвечены зеленым.
    fields_to_check = [
        ("first-name", "rgb(186, 219, 204)"),
        ("last-name", "rgb(186, 219, 204)"),
        ("address", "rgb(186, 219, 204)"),
        ("e-mail", "rgb(186, 219, 204)"),
        ("phone", "rgb(186, 219, 204)"),
        ("city", "rgb(186, 219, 204)"),
        ("country", "rgb(186, 219, 204)"),
        ("job-position", "rgb(186, 219, 204)"),
        ("company", "rgb(186, 219, 204)"),
    ]

    for field_name, expected_color in fields_to_check:
        field_input = wait.until(EC.presence_of_element_located((By.ID, field_name)))
        actual_color = field_input.value_of_css_property("border-color")
        assert (
            actual_color == expected_color
        ), f"Поле {field_name} должно быть выделено зеленым цветом"

    driver.quit()
