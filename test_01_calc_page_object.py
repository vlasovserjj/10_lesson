import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.MainPageCalc import MainPage



@allure.title("Тест работы калькулятора")
@allure.description("Проверяет работу калькулятора, нажатие на кнопки, работа с полем ввода времени ожидания ответа")
@allure.feature("UPDATE")
@allure.severity("critical")
def test_cart_counter():
    browser = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

    main_page = MainPage(browser)
    main_page.delay_clear()
    main_page.delay_input_field(45)
    main_page.click_to_button('7')
    main_page.click_to_button('+')
    main_page.click_to_button('8')
    main_page.click_to_button('=')
    monitor = main_page.example('15')
    assert monitor == '15'
    browser.quit()