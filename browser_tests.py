from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver import Remote as RemoteWebDriver
from contextlib import contextmanager
import time
import traceback


@contextmanager
def browser_open():
    try:
        browser = webdriver.Chrome()
        yield browser
    except WebDriverException as e:
        tb = traceback.format_exc()
        print(e)
        print(tb)
    finally:
        print("\nquit browser..")
        browser.quit()


if __name__ == "__main__":
    with browser_open() as browser:
        browser: RemoteWebDriver
        link = "http://ya.ru"
        link2 = "http://yandex.ru"
        browser.get(link)
        time.sleep(5)
        browser.switch_to
        browser.get(link2)
        time.sleep(5)
