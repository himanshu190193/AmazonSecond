import configparser

config = configparser.RawConfigParser()
config.read(".\\configurations\\config.ini")

class Read_Config:
    @staticmethod
    def get_url():
        url = config.get("Amazon Login Info", "url")
        return url

    @staticmethod
    def get_email():
        email = config.get("Amazon Login Info", "email")
        return email

    @staticmethod
    def get_password():
        password = config.get("Amazon Login Info", "password")
        return password

    @staticmethod
    def get_search_text():
        text = config.get("Amazon Login Info", "text")
        return text

    @staticmethod
    def get_search_text2():
        text2 = config.get("Amazon Login Info", "text2")
        return text2



