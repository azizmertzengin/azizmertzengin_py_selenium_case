import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException, TimeoutException
from consts import Url, OptimizedXPath

class QAJobs:
    def __init__(self, driver):
        self.driver = driver
        self.qa_jobs_button       = (By.XPATH, OptimizedXPath.QA_JOBS_BUTTON) #See all QA jobs butonu
        self.qa_filter_location   = (By.XPATH, OptimizedXPath.QA_FILTER_LOCATION) #Konum Filtresi
        self.qa_filter_department = (By.XPATH, OptimizedXPath.QA_FILTER_DEPARTMENT) #Departman filtresi
        self.qa_total_results     = (By.XPATH, OptimizedXPath.QA_TOTAL_RESULTS) #Gösterilen ilan sayısı
        self.qa_jobs_list         = (By.XPATH, OptimizedXPath.QA_JOBS_LIST) #İlanların listesi
    
    #Sayfaya url ile yönlendirme yapar
    def load(self):
        self.driver.get(Url.QA_JOBS)

    
    def is_loaded(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(self.qa_jobs_button))
            return True
        except TimeoutException:
            return False

    def click_qa_jobs(self, timeout=10):
        el = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(self.qa_jobs_button))
        el.click()

    def __select2_choose(self, trigger_locator, option_text, timeout=10):
        wait = WebDriverWait(self.driver, timeout)

        trigger = wait.until(EC.element_to_be_clickable(trigger_locator))
        trigger.click()

        try:
            wait.until(lambda d: d.find_element(*trigger_locator).get_attribute("aria-expanded") == "true")
        except Exception:
            pass

        option_xpath = f"//li[contains(@class,'select2-results__option') and normalize-space()='{option_text}']"
        option = wait.until(EC.presence_of_element_located((By.XPATH, option_xpath)))

        for _ in range(3):
            try:
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'nearest'});", option)
                ActionChains(self.driver).move_to_element(option).pause(0.1).click(option).perform()
                return True
            except (ElementClickInterceptedException, StaleElementReferenceException):
                option = wait.until(EC.presence_of_element_located((By.XPATH, option_xpath)))

        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'}); arguments[0].click();", option)
        return True

    def click_location_filter(self, location="Istanbul, Turkiye", timeout=10):
        return self.__select2_choose(self.qa_filter_location, location, timeout=timeout)

    def click_department_filter(self, department="Quality Assurance", timeout=10):
        return self.__select2_choose(self.qa_filter_department, department, timeout=timeout)

    def wait_ready(self, min_results=100, timeout=20):
        el = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(self.qa_total_results))
        WebDriverWait(self.driver, 15).until(lambda d: (el.text or el.get_attribute("textContent") or "").strip() != "")

        raw = (el.text or el.get_attribute("textContent") or "").strip()
        try:
            total = int(raw)
        except ValueError:
            digits = "".join(ch for ch in raw if ch.isdigit())
            total = int(digits) if digits else 0

        print(f"[LOG] totalResults: {total}")
        return total > min_results



    def has_jobs_for_department(self, department="Quality Assurance", timeout=15):
        wait = WebDriverWait(self.driver, timeout)

        wait.until(EC.presence_of_element_located(self.qa_jobs_list))

        elems = wait.until(EC.presence_of_all_elements_located(self.qa_jobs_list))
        count = len(elems)

        print(f"[LOG] '{department}' department’lı ilan sayısı: {count}")
        return count > 0


    def open_department_job_and_check_url(self, department="Quality Assurance", timeout=10):
        wait = WebDriverWait(self.driver, timeout)

        job_xpath = f"//*[@id='jobs-list']//div[contains(normalize-space(), '{department}')]"
        
        for attempt in range(3):
            try:
                job_card = wait.until(EC.visibility_of_element_located((By.XPATH, job_xpath)))
                
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center', inline:'nearest'});", job_card)
                time.sleep(0.3)
                
                ActionChains(self.driver).move_to_element(job_card).perform()
                time.sleep(0.2)                
                break
                
            except StaleElementReferenceException:
                if attempt == 2:  # Son deneme
                    raise
                print(f"[LOG] StaleElement yakalandı, yeniden deneniyor... (attempt {attempt + 1})")
                time.sleep(0.5)

        # 4) Hover sonrası çıkan "View Role" butonu
        view_role = wait.until(
            EC.element_to_be_clickable((By.XPATH, OptimizedXPath.QA_VIEW_ROLE)))
        
        all_windows_before = set(self.driver.window_handles)
        
        view_role.click()

        # 5) Yeni sekme/pencere açılmasını bekle
        wait.until(lambda d: len(d.window_handles) > len(all_windows_before))
        
        # Yeni açılan sekmeyi bul ve geç
        all_windows_after = set(self.driver.window_handles)
        new_window = (all_windows_after - all_windows_before).pop()
        self.driver.switch_to.window(new_window)
        
        # 6) Yeni sekmede URL kontrolü
        wait.until(lambda d: "jobs.lever.co" in d.current_url)
        current_url = self.driver.current_url
        print(f"[LOG] Redirected URL: {current_url}")

        assert "jobs.lever.co" in current_url, \
            f"Beklenen jobs.lever.co değil → {current_url}"
        return True
