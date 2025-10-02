from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from consts import OptimizedXPath

class CareersPage:
    def __init__(self, driver):
        self.driver = driver

    #İstenilen bloğun görünür olup olmadığını kontrol eder.
    def _is_block_visible(self, xpath: str, timeout: int = 10) -> bool:
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((By.XPATH, xpath))).is_displayed()

    def is_locations_visible(self) -> bool:
        return self._is_block_visible(OptimizedXPath.CAREERS_LOCATIONS)

    def is_teams_visible(self) -> bool:
        return self._is_block_visible(OptimizedXPath.CAREERS_TEAMS)

    def is_life_at_insider_visible(self) -> bool:
        return self._is_block_visible(OptimizedXPath.CAREERS_LIFE_AT_INSIDER)