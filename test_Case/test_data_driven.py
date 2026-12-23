from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base_page.Amazon_Login import AmazonLogin
from utilities import excel_utils
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
class Test_02amazonLogin:

    url = Read_Config.get_url()
    logger = Log_Maker.gen_log()
    path = ".\\test_data\\amazon_login_data.xlsx"


    def test_title_data_verification(self,setup):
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
            self.driver.save_screenshot(".\\screenshots\\screenshot.png")
        else:
            assert False

    def test_valid_login_data_driven(self,setup):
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
        
        self.rows =excel_utils.get_row_count(self.path, "Sheet1")

        for r in range(2, self.rows + 1):
            self.email = excel_utils.read_data(self.path, "Sheet1", r, 1)
            self.password = excel_utils.read_data(self.path, "Sheet1", r, 2)
            try:
                wait  = WebDriverWait(self.driver, 10)
                wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id = 'ap_email_login']")))
                self.lp.enter_email(self.email)
                self.lp.click_continue()
                self.lp.enter_password(self.password)
                self.lp.click_login()
            except TimeoutException:
                print("Current Title:", self.driver.title)







