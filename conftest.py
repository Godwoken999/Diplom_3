import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from api_methods import UserMethods
from helpers import generate_user_data, get_auth_headers
from pages.base_page import BasePage
from urls import Urls


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser = request.param

    if browser == 'chrome':
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
    else:
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )

    driver.set_window_size(1920, 1080)

    yield driver

    driver.quit()


@pytest.fixture
def created_user():
    user_data = generate_user_data()
    response = UserMethods.create_user(user_data)
    response_body = response.json()

    access_token = response_body.get('accessToken')
    refresh_token = response_body.get('refreshToken')

    yield user_data, access_token, refresh_token

    if access_token:
        UserMethods.delete_user(get_auth_headers(access_token))


@pytest.fixture
def authorized_driver(driver, created_user):
    _, access_token, refresh_token = created_user
    base_page = BasePage(driver)

    base_page.open_page(Urls.BASE_URL)
    base_page.set_user_tokens_to_local_storage(access_token, refresh_token)
    base_page.refresh_page()

    return driver