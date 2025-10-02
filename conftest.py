import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options

#Tarayıcının ayarları teste göre düzenlenir
@pytest.fixture
def driver():
    edge_options = Options()
    edge_options.add_argument("window-size=1920,1080")
    edge_options.add_argument("--disable-features=EdgeSignin")
    edge_options.add_argument("--disable-sync")
    drv = webdriver.Edge(options=edge_options)
    yield drv
    drv.quit()
