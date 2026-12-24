from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base_page.Amazon_Login import AmazonLogin
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
import pytest
from selenium.webdriver.remote.webdriver import WebDriver


class Test_amazonLogin:
    driver: WebDriver
    url = Read_Config.get_url()
    email = Read_Config.get_email()
    password = Read_Config.get_password()
    logger = Log_Maker.gen_log()


    def test_title_verification(self,setup):
        self.driver = setup
        self.driver.get(self.url)
        self.logger.info("********title_verification_log******")
        wait = WebDriverWait(self.driver, 10)

        exp_title = "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in"

        try:
            btn = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Continue shopping')]")))
            btn.click()
        except TimeoutException:
            print("continue execution")

        wait.until(EC.title_is(exp_title))
        act_title = self.driver.title
        if act_title == exp_title:
            assert True
            print(act_title)
            print(self.driver.current_url)
            self.driver.save_screenshot(".\\screenshots\\screenshot.png")
        else:
            assert False

    def test_valid_login(self,setup):
        self.driver = setup
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver,10)
        try:
            btn = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Continue shopping')]")))
            btn.click()
        except TimeoutException:
            print("continue execution")

        self.lp = AmazonLogin(self.driver)
        self.lp.click_signin()
        self.lp.enter_email(self.email)
        self.lp.click_continue()
        self.lp.enter_password(self.password)
        self.lp.click_login()

        field = self.driver.find_element(By.XPATH,"//input[@id = 'twotabsearchtextbox']")
        assert field.is_displayed()

        self.driver.close()







