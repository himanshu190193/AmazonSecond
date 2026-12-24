from base_page import Amazon_Login
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
from base_page.Amazon_Login import AmazonLogin

class Test_Window_Handle:
    url = Read_Config.get_url()
    email = Read_Config.get_email()
    password = Read_Config.get_password()
    logger = Log_Maker.gen_log()

    def test_window(self,setup):
        self.driver = setup
        self.driver.get(self.url)

        self.lp = AmazonLogin(self.driver)

