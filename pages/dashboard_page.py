from selenium.common import TimeoutException
from selenium.webdriver.common.by import By as by
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

        self.text_user = (by.XPATH, '//span[@id="header-username"]')

        self.menu = (by.XPATH, '//ul[@id="main-nav-menu"]')
        self.menu_itens = (by.XPATH, '//ul[@id="main-nav-menu"]/li')

    def user_is_visible(self, user:str):
        try:
            textUser = self.wait.until(ec.visibility_of_element_located(self.text_user)).text
            if textUser == user:
                return True
            else:
                return False
        except TimeoutException:
            return False
        except Exception:
            return False

    def menu_is_completo(self):
        try:
            self.wait.until(ec.visibility_of_element_located(self.menu))
            menuItens = self.driver.find_elements(*self.menu_itens)
            listaMenu = []
            for i in menuItens:
                listaMenu.append(i.text)
            listMenuCompleto = ["Dashboard", "Gerenciamento de Servidor", "Gerenciamento de Token", "Estatísticas de Uso", "Gerenciamento de Modelo", "Avaliação de Modelo", "API Console"]
            if listaMenu == listMenuCompleto:
                return True
            else: return False
        except TimeoutException:
            return False
        except Exception:
            return False