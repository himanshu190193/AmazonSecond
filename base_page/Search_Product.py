from selenium.webdriver.common.by import By


class SearchProduct:
    field_search = "input#twotabsearchtextbox"
    search_btn = "//span[@id = 'nav-search-submit-text']"

    def __init__(self, driver):
        self.driver = driver

    def click_search_field(self):
        self.driver.find_element(By.CSS_SELECTOR, self.field_search).click()

    def enter_search(self,text):
        self.driver.find_element(By.CSS_SELECTOR, self.field_search).send_keys(text)

    def enter_search2(self,text2):
        self.driver.find_element(By.CSS_SELECTOR, self.field_search).send_keys(text2)

    def click_search_btn(self):
        self.driver.find_element(By.XPATH, self.search_btn).click()

