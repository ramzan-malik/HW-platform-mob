import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from PageObjects.IUSide.Login import Login
from Utilities.BaseClass import BaseClass
import pytest


class TestLogin(BaseClass):

    # def __init__(self):
    #     self.driver = driver

    def test_login(self, get_mylogindata):

        try:
            time.sleep(1)
            self.driver.find_element(By.XPATH, "//span[contains(@aria-label, 'Close icon')]").click()
            time.sleep(2)
            BaseClass.login_to_page(self, get_mylogindata)
            global login
            login = Login(self.driver)
            action = ActionChains(self.driver)
            my_title = self.driver.title
            assert "Dashboard" in my_title

        except Exception as e:
            pytest.fail(f" An Exception Occurred: {e}")



