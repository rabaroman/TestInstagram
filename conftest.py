"""
Pytest configuration and fixtures
"""
import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from config.test_config import TestConfig
from utils.test_helpers import TestHelpers
from pages.instagram_home_page import InstagramHomePage
from pages.instagram_login_page import InstagramLoginPage
from pages.instagram_signup_page import InstagramSignupPage
from pages.instagram_feed_page import InstagramFeedPage
import os


@pytest.fixture(scope="session")
def browser():
    """Browser fixture for the entire test session"""
    with sync_playwright() as p:
        browser = p.chromium.launch(**TestConfig().get_browser_launch_options())
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def browser_context(browser: Browser):
    """Browser context fixture for each test"""
    cfg = TestConfig()
    ctx_opts = cfg.get_browser_context_options()
    storage_path = cfg.STORAGE_STATE_PATH
    if os.path.exists(storage_path):
        context = browser.new_context(storage_state=storage_path, **ctx_opts)
    else:
        context = browser.new_context(**ctx_opts)
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext):
    """Page fixture for each test"""
    page = browser_context.new_page()
    TestHelpers.create_directories()
    yield page
    page.close()


@pytest.fixture(scope="function")
def home_page(page: Page) -> InstagramHomePage:
    """Home page fixture"""
    page.goto(TestConfig.HOME_URL)
    return InstagramHomePage(page)


@pytest.fixture(scope="function")
def login_page(page: Page) -> InstagramLoginPage:
    """Login page fixture"""
    page.goto(TestConfig.LOGIN_URL)
    return InstagramLoginPage(page)


@pytest.fixture(scope="function")
def signup_page(page: Page) -> InstagramSignupPage:
    """Signup page fixture"""
    page.goto(TestConfig.SIGNUP_URL)
    return InstagramSignupPage(page)


@pytest.fixture(scope="function")
def feed_page(browser_context: BrowserContext) -> InstagramFeedPage:
    """Authorized feed page fixture with storage-state persistence.
    If no storage exists, will attempt login using INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD
    env vars, then save storage to reuse in subsequent runs.
    """
    cfg = TestConfig()
    page = browser_context.new_page()
    TestHelpers.create_directories()
    page.goto(cfg.LOGIN_URL)
    if 'login' in page.url:
        username = cfg.get_username()
        password = cfg.get_password()
        if not (username and password):
            pytest.skip('No storage state and no INSTAGRAM_USERNAME/INSTAGRAM_PASSWORD provided')
        login = InstagramLoginPage(page)
        login.fill_login_form(username=username, password=password)
        login.submit_form()
        page.wait_for_url(cfg.HOME_URL + '*', timeout=30000)
        browser_context.storage_state(path=cfg.STORAGE_STATE_PATH)
    page.goto(cfg.HOME_URL)
    feed = InstagramFeedPage(page)
    yield feed
    page.close()

@pytest.fixture(autouse=True)
def setup_test_environment():
    """Setup test environment before each test"""
    TestHelpers.create_directories()
    yield
    # Cleanup after test if needed
