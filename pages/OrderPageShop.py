import allure
from selenium.webdriver.common.by import By

class Order:
    def __init__(self, driver):
        """
        Инициализация драйвера. Ожидание прогрузки файла (4 сек). Раскрытие браузера на весь экран
        """
        self._driver = driver
        self._driver.implicitly_wait(4)
        self._driver.maximize_window()


    def first_name(self, term : str)->None :
        with allure.step("Заполнение информации: Ввод имени"):
            """
            Заполнение информации: Ввод имени
            """
            self._driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys(term)
    
    def last_name(self, term : str)->None :
        with allure.step("Заполнение информации: Ввод фамилии"):
            """
            Заполнение информации: Ввод фамилии
            """
            self._driver.find_element(By.CSS_SELECTOR, "#last-name").send_keys(term)

    def postal_code(self, term : str)->None :
        with allure.step("Заполнение информации: почтовый индекс"):
            """
            Заволнение информации: почтовый индекс
            """
            self._driver.find_element(By.CSS_SELECTOR, "#postal-code").send_keys(term)

    def continue_click(self)->None :
        with allure.step("Нажать на кнопку 'continue'"):
            """
            Нажать на кнопку "continue"
            """
            self._driver.find_element(By.CSS_SELECTOR, "#continue").click()


    def sum(self)-> str :
        with allure.step("вывод информации о сумме цены товаров"):
            """
            вывод информации о сумме цены товаров
            """
            price = self._driver.find_element(By.CLASS_NAME, "summary_total_label").text
            return price