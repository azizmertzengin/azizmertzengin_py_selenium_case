from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.qa_jobs import QAJobs
import time

#Ana sayfanın yüklendiğini doğrular ve careers sayfasına gidip yüklendiğini doğrular.
def test_home_to_careers(driver):
    home = HomePage(driver)
    home.load()
    assert home.is_loaded(), "Ana sayfa yüklenmedi (logo görünür değil)."

    # 2) NavBar -> Company -> Careers
    home.header.click_company()
    home.header.click_company_careers()

    careers_page = CareersPage(driver)
    assert careers_page.is_locations_visible()
    assert careers_page.is_teams_visible()
    assert careers_page.is_life_at_insider_visible()

# QA Jobs sayfasını aç ve yüklendiğini doğrula, Bütün iş ilanlarını yükledikten sonra Istanbul lokasyonlu QA ilanlarını filtrele ve kalan ilanı aç. Sayfayı doğrula.
def test_qa_jobs(driver):
    qaJobs = QAJobs(driver)
    qaJobs.load()
    assert qaJobs.is_loaded(), "QA Positions Sayfası Yüklenemedi (See All Positions Butonu Tıklanabilir Değil)."

    qaJobs.click_qa_jobs()
    assert qaJobs.wait_ready(min_results=100), "QA Open Positions filtreleri tam yüklenmedi."
    qaJobs.click_location_filter("Istanbul, Turkiye")
    qaJobs.click_department_filter("Quality Assurance")

    assert qaJobs.has_jobs_for_department("Quality Assurance"), "Filtre sonrası #jobs-list içinde 'Quality Assurance' ilanı bulunamadı."
    assert qaJobs.open_department_job_and_check_url("Quality Assurance"), "View Role sonrası yönlendirme jobs.lever.co değil!"
