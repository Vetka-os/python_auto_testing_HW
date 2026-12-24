from selenium import webdriver
from pages.calc_page import Calculator


def test_time_delay():
    driver = webdriver.Chrome()
    calculator = Calculator(
        driver, "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    )
    # 1) Откройте страницу: https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html в Google Chrome.
    calculator.open_page_calc()

    # 2) В поле ввода по локатору #delay введите значение 45.
    calculator.delay_input("45")

    # 3)Нажмите на кнопки:
    # 7 + 8
    calculator.calc_button_click("7")
    calculator.calc_button_click("+")
    calculator.calc_button_click("8")

    # Засекаем время до нажатия на '='
    start_time = calculator.to_time()
    calculator.calc_button_click("=")

    # Ждем появления результата
    result_text = calculator.get_result_text(15)

    # Засекаем время после, вычисляем фактическую задержку
    end_time = calculator.to_time()
    actual_delay = end_time - start_time

    # 4) Проверьте (assert), что в окне отобразится результат 15 через 45 секунд.
    assert actual_delay >= 45, f"Задержка была слишком маленькой: {actual_delay} секунд"
    assert result_text == "15", "Результат не равен 15!"

    driver.quit()
