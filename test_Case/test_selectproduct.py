from click import argument
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from base_page.Amazon_Login import AmazonLogin

from base_page.Search_Product import SearchProduct
from selenium.webdriver.support import expected_conditions as EC
from utilities.read_properties import Read_Config

class Test_Select_Product:

    url = Read_Config.get_url()
    email = Read_Config.get_email()
    password = Read_Config.get_password()
    text = Read_Config.get_search_text()
    text2 = Read_Config.get_search_text2()

    def test_search_product(self,setup):
        self.driver = setup
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver, 10)
        try:
            btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Continue shopping')]")))
            btn.click()
        except TimeoutException:
            print("continue execution")

        self.lp = AmazonLogin(self.driver)
        self.lp.click_signin()
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id = 'ap_email_login']")))
        self.lp.enter_email(self.email)
        self.lp.click_continue()
        self.lp.enter_password(self.password)
        self.lp.click_login()

        field = self.driver.find_element(By.XPATH, "//input[@id = 'twotabsearchtextbox']")
        assert field.is_displayed()
        self.lp = SearchProduct(self.driver)
        self.lp.click_search_field()
        self.lp.enter_search(self.text)
        self.lp.click_search_btn()


        # self.driver.back()
        # self.driver.forward()
        path = "//span[contains(text(),'Apple')]/preceding-sibling::div[contains(@class,'a-checkbox')]//label"
        element = self.driver.find_element(By.XPATH,path)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        try:
            wait = WebDriverWait(self.driver, 10)
            wait.until(EC.element_to_be_clickable((By.XPATH,path))).click()
        except TimeoutException:
            print("continue execution")
        # element = self.driver.find_elements(By.XPATH,"//ul[@id='filter-p_123']/span/span/li/span/a/span")
        # for x in range(len(element)):
        #     if x<2:
        #         element[x].click()

        drop_down = self.driver.find_element(By.CSS_SELECTOR,"select#searchDropdownBox")
        item = Select(drop_down)
        item.select_by_visible_text("Books")

        all_item = item.options
        for item in all_item:
            print(item.text)

        self.lp.click_search_field()
        field = self.driver.find_element(By.CSS_SELECTOR,"input#twotabsearchtextbox")
        field.clear()

        self.lp.enter_search2(self.text2)
        self.lp.click_search_btn()

        path = "//input[@aria-label = 'Add Apsara Absolute Extra Dark Pencils - Pack of 10 to cart']"
        element = self.driver.find_element(By.XPATH,path)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        try:
            wait = WebDriverWait(self.driver, 10)
            wait.until(EC.element_to_be_clickable((By.XPATH,path))).click()

        except TimeoutException:
            print("continue execution")
















