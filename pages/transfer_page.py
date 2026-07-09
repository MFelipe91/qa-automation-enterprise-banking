from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class TransferPage(BasePage): # <-- AQUÍ ESTÁ LA CORRECCIÓN: Debe decir BasePage
    TRANSFER_LINK = (By.LINK_TEXT, "Transfer Funds")
    AMOUNT_INPUT = (By.ID, "amount")
    TRANSFER_BUTTON = (By.XPATH, "//input[@value='Transfer']")
    SUCCESS_MESSAGE = (By.XPATH, "//h1[text()='Transfer Complete!']")
    
    def navigate_to_transfer(self):
        self.click(self.TRANSFER_LINK)
        self.wait.until(EC.element_to_be_clickable(self.AMOUNT_INPUT))

    def execute_transfer(self, amount):
        self.type(self.AMOUNT_INPUT, amount)
        self.click(self.TRANSFER_BUTTON)

    def is_transfer_successful(self):
        return self.find(self.SUCCESS_MESSAGE).is_displayed()

    def get_account_balance(self):
        """Extrae el saldo de forma ultra-resiliente."""
        self.driver.get("https://parabank.parasoft.com/parabank/overview.htm")
        # Esperamos dinámicamente a que cualquier celda con un signo de dinero esté visible
        balance_element = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//td[contains(text(), '$')]")))
        return float(balance_element.text.replace("$", "").replace(",", ""))