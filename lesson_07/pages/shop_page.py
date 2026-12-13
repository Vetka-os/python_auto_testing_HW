from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ShopPage:
    USER_NAME = (By.CSS_SELECTOR, '[data-test="username"]')
    PASSWORD = (By.CSS_SELECTOR, '[data-test="password"]')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-test="login-button"]')
    LABS_BACKPACK = (By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-backpack"]')
    SAUCE_LABS_BOLT_T_SHIRT = (
        By.CSS_SELECTOR,
        '[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]',
    )
    SAUCE_LABS_ONESIE = (By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-onesie"]')
    CART = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    CHECKOUT = (By.CSS_SELECTOR, '[data-test="checkout"]')
    FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE = (By.CSS_SELECTOR, '[data-test="continue"]')
    TOTAL = (By.CSS_SELECTOR, '[data-test="total-label"]')

    def __init__(self, driver, url):
        self.wait = WebDriverWait(driver, 10)
        self.url = url
        self.driver = driver

    def open_shop(self):
        # Открываем страницу магазина по указанному адресу
        self.driver.get(self.url)

    def authorization(self, user_name, password):
        # Ждём появления поля для имени пользователя и вводим логин
        user_name_input = self.wait.until(
            EC.presence_of_element_located(self.USER_NAME)
        )
        user_name_input.clear()
        user_name_input.send_keys(user_name)

        # Ищем поле пароля, очищаем его и вводим пароль
        password_input = self.driver.find_element(*(self.PASSWORD))
        password_input.clear()
        password_input.send_keys(password)

        # Ждём, пока кнопка входа станет активной, и нажимаем её
        login_button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        login_button.click()

    def add_to_cart(self, product_name):
        # Приводим название товара к формату, используемому в data-test
        safe_name = product_name.lower().replace(" ", "-")
        locator = (By.CSS_SELECTOR, f'[data-test="add-to-cart-{safe_name}"]')

        # Ждём появления кнопки добавления товара и нажимаем её
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def go_to_cart(self):
        # Переходим в корзину, нажав на её кнопку
        self.wait.until(EC.element_to_be_clickable(self.CART)).click()

    def checkout_button_click(self):
        # Нажимаем кнопку оформления заказа
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT)).click()

    def fill_out_form(self, first_name, last_name, postal_code):
        # Ждём появления поля имени, очищаем его и вводим имя
        first_name_input = self.wait.until(
            EC.presence_of_element_located(self.FIRST_NAME)
        )
        first_name_input.clear()
        first_name_input.send_keys(first_name)

        # Ищем поле фамилии, очищаем его и вводим фамилию
        last_name_input = self.driver.find_element(*(self.LAST_NAME))
        last_name_input.clear()
        last_name_input.send_keys(last_name)

        # Ищем поле почтового индекса, очищаем его и вводим индекс
        postal_code_input = self.driver.find_element(*(self.POSTAL_CODE))
        postal_code_input.clear()
        postal_code_input.send_keys(postal_code)

        # Нажимаем continue для отправки заполненной формы
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()

    def total_label_text(self):
        # Получаем текст с итоговой суммой заказа
        total = self.wait.until(EC.presence_of_element_located(self.TOTAL))
        return total.text
