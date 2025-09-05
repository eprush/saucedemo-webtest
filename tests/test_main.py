"""  """
from selenium.common import NoAlertPresentException
from selenium.webdriver.common.by import By
from contextlib import nullcontext as does_not_raise
from time import sleep
import pytest
import allure
from selenium.webdriver import Remote

from config import Steps


class AuthSteps(Steps):
    @allure.step("Вводим логин")
    def enter_login(self, login: str) -> None:
        element = self._driver.find_element(By.ID, "user-name")
        element.send_keys(login)
        sleep(1)

    @allure.step("Вводим пароль")
    def enter_password(self, password: str) -> None:
        element = self._driver.find_element(By.ID, "password")
        element.send_keys(password)
        sleep(1)

    @allure.step("Нажимаем кнопку Login")
    def click(self) -> None:
        element = self._driver.find_element(By.ID, "login-button")
        element.click()
        sleep(1)

    @allure.step("Проверка, что открыта страница с товарами")
    def check_goods_page(self) -> None:
        element = self._driver.find_element(By.CLASS_NAME, "inventory_list")
        items = element.find_elements(By.CLASS_NAME, "inventory_item")
        assert len(items) >= 1
        print("\nDescription of the first product:")
        print(items[0].find_element(By.CLASS_NAME, "inventory_item_desc").text)
        sleep(1)


@pytest.mark.parametrize("login", ["standard_user"])
@pytest.mark.parametrize("password", ["secret_sauce"])
@allure.title("Проверка аутентификации и авторизации пользователя")
def test_auth(driver: Remote, login: str, password: str) -> None:
    allure.dynamic.parameter("login", login)
    allure.dynamic.parameter("password", password)

    steps = AuthSteps(driver)
    sleep(1)

    steps.enter_login(login)
    steps.enter_password(password)
    steps.click()

    with pytest.raises(NoAlertPresentException):
        alert_obj = driver.switch_to.alert
        print(f"Alert message: {alert_obj.text}")
        alert_obj.dismiss()

    with does_not_raise():
        steps.check_goods_page()
