from typing import assert_never
import pytest
from selenium import webdriver
import allure

from config import test_browser, Browser


@pytest.fixture(scope="session")
def url() -> str:
    return "https://www.saucedemo.com/"


@pytest.fixture(scope="session")
@allure.title("Используемый браузер")
def driver(url: str) -> webdriver.Remote:
    match test_browser:
        case Browser.CHROME:
            driver: webdriver.Remote = webdriver.Chrome()
        case Browser.EDGE:
            driver: webdriver.Remote = webdriver.Edge()
        case Browser.FIREFOX:
            driver: webdriver.Remote = webdriver.Firefox()
        case _ as unreachable:
            assert_never(unreachable)
    driver.get(url)
    return driver


