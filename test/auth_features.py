import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

@pytest.fixture
def driver():
    service = Service(r'C:\Testing\chromedriver-win64\chromedriver.exe')
    option = webdriver.ChromeOptions()
    option.binary_location = r'C:\Testing\chrome-win64\chrome.exe'
    driver_feito = webdriver.Chrome(service=service, options=option)
    yield driver_feito
    driver_feito.quit()

@allure.epic("test_01_login_correct_credentials")
@allure.feature("test_01_login_correct_credentials")
@allure.story("Login do Usuário - Credenciais Corretas")
class TestLoginPage:

    @allure.title("Verificar se vai para a pagina de dashboard com credenciais corretas")
    def test_credenciais_corretas_login(self, driver):
        with allure.step("Inserir os dados nos campos e navegar para "):
            login_page = LoginPage(driver)
            assert login_page.logar(user='admin', password='Admin@123') == True
            allure.attach(driver.get_screenshot_as_png(), name="Validacao_login_correto", attachment_type=allure.attachment_type.PNG)

    @allure.title("Verificar se o nome do usuario está correto na tela")
    def test_nome_usuario_esta_visivel(self, driver):
        with allure.step("Busca pelo nome do usuario no canto superior direito na tela de dashboard"):
            login_page = LoginPage(driver)
            login_page.logar(user='admin', password='Admin@123')
            dash_page = DashboardPage(driver)
            assert dash_page.user_is_visible("admin") == True
            allure.attach(driver.get_screenshot_as_png(), name="Nome_usuario_visivel", attachment_type=allure.attachment_type.PNG)

    @allure.title("Verificar se o menu está completo na barra de navegação")
    def test_menu_esta_completo(self, driver):
        with allure.step("Busca pelos nomes do menu"):
            login_page = LoginPage(driver)
            login_page.logar(user='admin', password='Admin@123')
            dash_page = DashboardPage(driver)
            assert dash_page.menu_is_completo() == True
            allure.attach(driver.get_screenshot_as_png(), name="Menu_Navegacao_Completo", attachment_type=allure.attachment_type.PNG)