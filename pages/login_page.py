from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//input[@value='Log In']")
    ERROR_MESSAGE = (By.CLASS_NAME, "error")
    # --- NUEVO SELECTOR DE SEGURIDAD ---
    LOGOUT_LINK = (By.LINK_TEXT, "Log Out")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://parabank.parasoft.com/parabank/index.htm"

    def load(self):
        self.visit(self.url)

    def login_with_credentials(self, username, password):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_text(self):
        return self.find(self.ERROR_MESSAGE).text

    # --- NUEVA ACCIÓN DE SEGURIDAD ---
    def logout(self):
        """Ejecuta el cierre de sesión seguro."""
        self.click(self.LOGOUT_LINK)