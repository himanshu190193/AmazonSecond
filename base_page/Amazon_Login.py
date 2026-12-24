from selenium.webdriver.common.by import By


class AmazonLogin:
    btn_signin = "//span[contains(text(), 'Hello, sign in')]"
    textbox_email = "//input[@id = 'ap_email_login']"
    btn_continue = "input.a-button-input"
    textbox_password = "input#ap_password"
    btn_login = "input#signInSubmit"

    def __init__(self, driver):
        self.driver = driver

    def click_signin(self):
        element = self.driver.find_element(By.XPATH, self.btn_signin)
        element.click()


    def enter_email(self, email):
        element = self.driver.find_element(By.XPATH, self.textbox_email)
        element.send_keys(email)



    def click_continue(self):
        self.driver.find_element(By.CSS_SELECTOR, self.btn_continue).click()

    def enter_password(self,password):
        self.driver.find_element(By.CSS_SELECTOR, self.textbox_password).send_keys(password)

    def click_login(self):
        self.driver.find_element(By.CSS_SELECTOR, self.btn_login).click()