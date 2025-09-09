"""
Instagram Home Page Object Model
"""
from playwright.sync_api import Page

from config.test_config import TestConfig
from .base_page import BasePage
from .page_interface import NavigationPageInterface


class InstagramHomePage(BasePage, NavigationPageInterface):

    def __init__(self, page: Page):
        # Initialize locators first
        self.login_link = page.locator('a[href="/accounts/login/"]')
        self.signup_link = page.locator('a[href="/accounts/emailsignup/"]')
        self.about_link = page.locator('a[href="https://about.instagram.com/"]')
        self.footer_links = page.locator('footer a')
        self.forgot_password_link = page.locator('a[href="/accounts/password/reset/"]')
        self.meta_link = page.locator('a[href="https://about.meta.com/"]')

        
        # Call parent constructor
        super().__init__(page)
    
    def _validate_page(self) -> None:
        """Validate that we're on the home page"""
        self.page.wait_for_url(TestConfig.BASE_URL, timeout=10000)
        # Wait for either signup link to be visible
        self.signup_link.wait_for(state="visible", timeout=5000)
    
    def get_page_title(self) -> str:
        """Get the page title"""
        return self.page.title()
    
    def navigate_to_login(self) -> None:
        """Navigate to login page"""
        self.click_element(self.login_link)
    
    def navigate_to_signup(self) -> None:
        """Navigate to signup page"""
        self.click_element(self.signup_link)

    def navigate_to_home(self) -> None:
        """Navigate to home page (already on home page)"""
        self.page.goto(TestConfig.BASE_URL)

    def is_signup_link_visible(self) -> bool:
        """Check if signup link is visible"""
        return self.is_element_visible(self.signup_link)

    def get_footer_links_count(self) -> int:
        """Get count of footer links"""
        return self.footer_links.count()

    def is_forgot_password_link_visible(self) -> bool:
        """Check if forgot password link is visible"""
        return self.is_element_visible(self.forgot_password_link)
    
    def is_meta_link_visible(self) -> bool:
        """Check if Meta link is visible"""
        return self.is_element_visible(self.meta_link)
    
    def is_about_link_visible(self) -> bool:
        """Check if About link is visible"""
        return self.is_element_visible(self.about_link)