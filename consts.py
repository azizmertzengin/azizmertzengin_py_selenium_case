class XPath:
    NAVBAR_COMPANY = '/html/body/nav/div[2]/div/ul[1]/li[6]/a'

class CSSSelector:
    LOGO = "a.navbar-brand"

class OptimizedXPath:
    COMPANY_CAREERS = "//a[text()='Careers']"

    CAREERS_LOCATIONS = "//section[@id='career-our-location']"
    CAREERS_TEAMS = "//section[@id='career-find-our-calling']"
    CAREERS_LIFE_AT_INSIDER = "//h2[normalize-space()='Life at Insider']"

    QA_JOBS_BUTTON = "//a[contains(text(),'See all QA jobs')]"
    QA_FILTER_DEPARTMENT = '//*[@id="select2-filter-by-department-container"]'
    QA_FILTER_LOCATION = '//*[@id="select2-filter-by-location-container"]'
    QA_TOTAL_RESULTS = "//*[@id='deneme']"
    QA_JOBS_LIST = "//*[@id='jobs-list']"

    QA_VIEW_ROLE = "//*[@id='jobs-list']//a[normalize-space()='View Role']"
class Url:
    HOMEPAGE = 'https://useinsider.com/'
    QA_JOBS = ' https://useinsider.com/careers/quality-assurance/'

