from selenium import webdriver
from pages.shop_page import ShopPage


def test_purchase_price_comparison():
    driver = webdriver.Firefox()
    shop = ShopPage(driver, "https://www.saucedemo.com/")

    # 1) Откройте сайт магазина: https://www.saucedemo.com/ в FireFox.
    shop.open_shop()

    # 2) Авторизуйтесь как пользователь standard_user
    shop.authorization("standard_user", "secret_sauce")

    # 3) Добавьте в корзину товары:
    # Sauce Labs Backpack.
    shop.add_to_cart("Sauce Labs Backpack")
    # Sauce Labs Bolt T-Shirt.
    shop.add_to_cart("Sauce Labs Bolt T-Shirt")
    # Sauce Labs Onesie.
    shop.add_to_cart("Sauce Labs Onesie")

    # 4) Перейдите в корзину.
    shop.go_to_cart()

    # 5) Нажмите Checkout.
    shop.checkout_button_click()

    # 6) Заполните форму своими данными:имя, фамилия, почтовый индекс
    # 7) Нажмите кнопку Continue.
    shop.fill_out_form("Mike", "Wazowski", "2543")

    # 8) Прочитайте со страницы итоговую стоимость (Total).
    total_text = shop.total_label_text()

    # 9) Закройте браузер.
    driver.quit()

    # 10) Проверьте, что итоговая сумма равна $58.29
    assert (
        "$58.29" in total_text
    ), f"Ожидалась сумма $58.29, но получили: '{total_text}'"
