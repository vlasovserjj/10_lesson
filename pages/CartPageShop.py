import allure
from selenium.webdriver.common.by import By

class Cart:
    def __init__(self, driver):
        """
        Инициализация драйвера. Ожидание прогрузки файла (4 сек). Раскрытие браузера на весь экран
        """
        self._driver = driver
        self._driver.implicitly_wait(4)
        self._driver.maximize_window()


    def click_chek(self):
        with allure.step("Нажатие на кнопку 'checkout'"):
            """
            Нажатие на кнопку "checkout"
            """
            self._driver.find_element(By.CSS_SELECTOR, "#checkout").click()