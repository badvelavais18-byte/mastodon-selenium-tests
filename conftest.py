import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://mastodon.social"
EMAIL    = "badvelavais18@gmail.com"
PASSWORD = "ab_200102"
ACCESS_TOKEN = "i9rqh52QlG8irKNLKNVMg8QacA3HgNq2T76_iakSvBU"

@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--ignore-certificate-errors")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(
        service=service, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()