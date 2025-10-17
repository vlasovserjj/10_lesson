import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage:

    def __init__(self, driver):
        """
        Инициализация драйвера. Ожидание прогрузки файла (4 сек). Раскрытие браузера на весь экран
        """
        self._driver = driver
        self._driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        self._driver.implicitly_wait(4)
        self._driver.maximize_window()


    #очистить поле ожидания
    def delay_clear(self):
        with allure.step("Очистка поля ввода"):
            """
            Очистить поле ввода времени ожидания (в секундах) результата вычисления.
            Выполняется в случае если поле ввода заполнено.
            """
            self._driver.find_element(By.CSS_SELECTOR, "#delay").clear()

    #ввести число в поле ожидания
    def delay_input_field(self, term : int)-> None:
        with allure.step("Заполнить поле ввода времени ожидания решения"):
            """
            Заполнить поле ввода времени (в секундах) ожидания результата вычисления
            """
            self._driver.find_element(By.CSS_SELECTOR, "#delay").send_keys(term)

    #нажать кнопки калькулятора
    def click_to_button(self, term : None):
        with allure.step("определение кнопки калькулятора"):
            """
            Нажать на соответствующую 'кнопку' калькулятора для необходимых вычислений.
            Метод сделан таким образом, что позволяет ввести любую цифру или символы "+-*/"
            """
            button_locator = "//span[text()='{}']"   
            button_to_click = (term)
        with allure.step("Нажатие на кнопку"):
            self._driver.find_element(By.XPATH, button_locator.format(button_to_click)).click()

    #результат
    def example(self, expected_result :int) -> int:
        with allure.step("Нажатие на кнопку '='"):
            """
            Нажать на кнопку "="
            """
            waiter = WebDriverWait(self._driver, 50)
            waiter.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, 'div.screen'), expected_result))
            return expected_result
    


    

