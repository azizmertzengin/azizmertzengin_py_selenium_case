from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from consts import Url
from .header import Header

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.header = Header(driver)

    #Sayfaya url ile yönlendirme yapar
    def load(self):
        self.driver.get(Url.HOMEPAGE)

    #Logonun görünür olmasına bakarak sayfanın yüklendiğini doğrular
    def is_loaded(self, timeout=10):
        return self.header.wait_logo_visible(timeout=timeout)
