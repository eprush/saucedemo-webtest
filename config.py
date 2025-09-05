from dotenv import dotenv_values
from enum import StrEnum
from selenium.webdriver import Remote


class Steps:
    def __init__(self, driver: Remote):
        self._driver = driver


class Browser(StrEnum):
    CHROME = "Chrome"
    EDGE = "Edge"
    FIREFOX = "Firefox"


config = dotenv_values(".env")
tmp = config.get("TEST_BROWSER")

if tmp is not None:
    test_browser: Browser = Browser(tmp)
else:
    raise ValueError(f"Invalid environment variable TEST_BROWSER is not found")
