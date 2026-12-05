from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_purchase_price_comparison():
    driver = webdriver.Firefox()
    wait = WebDriverWait(driver, 10)

    # 1) Откройте сайт магазина: https://www.saucedemo.com/ в FireFox.
    driver.get("https://www.saucedemo.com/")

    # 2) Авторизуйтесь как пользователь standard_user
    user_name_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="username"]'))
    )
    user_name_input.clear()
    user_name_input.send_keys("standard_user")
    password_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="password"]'))
    )
    password_input.clear()
    password_input.send_keys("secret_sauce")
    login_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="login-button"]'))
    )
    login_button.click()

    # 3) Добавьте в корзину товары:

    # Sauce Labs Backpack.
    labs_backpack_add_cart = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-backpack"]')
        )
    )
    labs_backpack_add_cart.click()
    # Sauce Labs Bolt T-Shirt.
    labs_bolt_tshirt_add_cart = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]')
        )
    )
    labs_bolt_tshirt_add_cart.click()
    # Sauce Labs Onesie.
    labs_onesie_add_cart = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-onesie"]')
        )
    )
    labs_onesie_add_cart.click()

    # 4) Перейдите в корзину.
    shopping_cart_link = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
        )
    )
    shopping_cart_link.click()

    # 5) Нажмите Checkout.
    checkout_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="checkout"]'))
    )
    checkout_button.click()

    # 6) Заполните форму своими данными:

    # имя
    first_name_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="firstName"]'))
    )
    first_name_input.clear()
    first_name_input.send_keys("Mike")
    # фамилия
    last_name_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="lastName"]'))
    )
    last_name_input.clear()
    last_name_input.send_keys("Wazowski")
    # почтовый индекс
    postal_code_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="postalCode"]'))
    )
    postal_code_input.clear()
    postal_code_input.send_keys("2543")

    # 7) Нажмите кнопку Continue.
    continue_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="continue"]'))
    )
    continue_button.click()

    # 8) Прочитайте со страницы итоговую стоимость (Total).
    total_label = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="total-label"]'))
    )
    total_text = total_label.text

    # 9) Закройте браузер.
    driver.quit()

    # 10) Проверьте, что итоговая сумма равна $58.29
    assert (
        "$58.29" in total_text
    ), f"Ожидалась сумма $58.29, но получили: '{total_text}'"
