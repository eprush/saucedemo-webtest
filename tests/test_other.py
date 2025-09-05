import allure
from selenium.webdriver.common.by import By
from contextlib import nullcontext as does_not_raise
from selenium.webdriver import Remote
from time import sleep

from config import Steps


class LogoutSteps(Steps):
    @allure.step("Выход залогиненного пользователя")
    def logout(self) -> None:
        element = self._driver.find_element(By.ID, "react-burger-menu-btn")
        element.click()
        sleep(1)
        element = self._driver.find_element(By.ID, "logout_sidebar_link")
        sleep(1)
        element.click()

    @allure.step("Проверка, что открыта страница авторизации")
    def check_login_page(self) -> None:
        self._driver.find_element(By.ID, "user-name")
        self._driver.find_element(By.ID, "password")
        sleep(1)


def test_logout(driver: Remote) -> None:
    steps = LogoutSteps(driver)

    steps.logout()

    with does_not_raise():
        steps.check_login_page()
