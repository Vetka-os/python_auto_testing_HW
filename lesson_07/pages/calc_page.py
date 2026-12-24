from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class Calculator:

    DELAY = (By.ID, "delay")
    CALC_RESULT = (By.CSS_SELECTOR, ".screen")
    CALC_BUTTONS = {
        "7": (By.XPATH, "//span[text()='7']"),
        "8": (By.XPATH, "//span[text()='8']"),
        "+": (By.XPATH, "//span[text()='+']"),
        "=": (By.XPATH, "//span[text()='=']"),
    }

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, 50)

    def open_page_calc(self):
        # Открываем страницу калькулятора по указанному адресу.
        self.driver.get(self.url)

    def delay_input(self, delay_value):
        # Ждём появления поля задержки, очищаем его и вводим новое значение.
        delay = self.wait.until(EC.presence_of_element_located(self.DELAY))
        delay.clear()
        delay.send_keys(str(delay_value))

    def calc_button_click(self, button_text):
        # Получаем локатор кнопки по её тексту и ждём, пока она станет доступна для клика.
        locator = self.CALC_BUTTONS[button_text]
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def to_time(self):
        # Возвращаем текущее время в секундах с начала отсчета.
        return time.time()

    def get_result_text(self, expected_res):
        # Ждём, пока на экране калькулятора появится ожидаемый результат.
        self.wait.until(
            EC.text_to_be_present_in_element(self.CALC_RESULT, str(expected_res))
        )
        # Считываем и возвращаем текст с экрана калькулятора.
        return self.driver.find_element(*self.CALC_RESULT).text
