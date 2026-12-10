import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_time_delay():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 50)

    # 1) Откройте страницу: https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html в Google Chrome.
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # 2) В поле ввода по локатору #delay введите значение 45.
    delay_input = wait.until(EC.presence_of_element_located((By.ID, "delay")))
    delay_input.clear()
    delay_input.send_keys("45")

    # 3)Нажмите на кнопки:
    # 7
    button_7 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='7']")))
    button_7.click()
    # +
    button_plus = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='+']"))
    )
    button_plus.click()
    # 8
    button_8 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='8']")))
    button_8.click()

    # Засекаем время до нажатия на '='
    start_time = time.time()

    # =
    button_equals = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='=']"))
    )
    button_equals.click()

    # Ждем появления результата
    wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15"))

    # Засекаем время после, вычисляем фактическую задержку
    end_time = time.time()
    actual_delay = end_time - start_time

    # 4) Проверьте (assert), что в окне отобразится результат 15 через 45 секунд.
    assert actual_delay >= 45, f"Задержка была слишком маленькой: {actual_delay} секунд"
    assert (
        driver.find_element(By.CSS_SELECTOR, ".screen").text == "15"
    ), "Результат не равен 15!"

    driver.quit()
