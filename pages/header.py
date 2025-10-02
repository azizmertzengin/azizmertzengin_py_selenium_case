from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from consts import XPath, OptimizedXPath, CSSSelector

class Header:
    def __init__(self, driver):
        self.driver = driver
        self.logo = (By.CSS_SELECTOR, CSSSelector.LOGO)
        self.company_menu = (By.XPATH, XPath.NAVBAR_COMPANY)
        self.company_careers = (By.XPATH, OptimizedXPath.COMPANY_CAREERS)

    def wait_logo_visible(self, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(self.logo)).is_displayed()

    def click_company(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(self.company_menu)).click()

    def click_company_careers(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(self.company_careers)).click()
