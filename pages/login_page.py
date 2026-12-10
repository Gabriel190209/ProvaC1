from selenium.common import TimeoutException
from selenium.webdriver.common.by import By as by
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()
        self.driver.get("http://127.0.0.1:5500/plataforma_ia.html")

        self.campo_user = (by.XPATH, '//input[@name="username"]')
        self.campo_pass = (by.XPATH, '//input[@name="password"]')
        self.button_login = (by.XPATH, '//button[@id="btn-login"]')

    def logar(self, user:str, password:str):
        try:
            self.wait.until(ec.element_to_be_clickable(self.campo_user)).send_keys(user)
            self.wait.until(ec.element_to_be_clickable(self.campo_pass)).send_keys(password)
            self.wait.until(ec.element_to_be_clickable(self.button_login)).click()
            if self.driver.current_url == "http://127.0.0.1:5500/dashboard":
                return True
            else:
                return False
        except TimeoutException:
            return False
        except Exception:
            return False