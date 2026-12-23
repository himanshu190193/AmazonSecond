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

