"""
Instagram Login Page Object Model
"""
from playwright.sync_api import Page

from .base_page import BasePage
from .page_interface import AuthenticationPageInterface, FormPageInterface


class InstagramLoginPage(BasePage, AuthenticationPageInterface, FormPageInterface):

    def __init__(self, page: Page):
        # Initialize locators first
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.locator('button[type="submit"]')
        self.signup_link = page.locator('a[href="/accounts/emailsignup/"]')
        self.forgot_password_link = page.locator('a[href="/accounts/password/reset/"]')

        # Call parent constructor
        super().__init__(page)
    
    def _validate_page(self) -> None:
        """Validate that we're on the login page"""
        self.page.wait_for_url("**/accounts/login/**", timeout=10000)
        self.username_input.wait_for(state="visible", timeout=5000)
    
    def get_page_title(self) -> str:
        """Get the page title"""
        return self.page.title()
    
    def is_login_form_visible(self) -> bool:
        """Check if login form is visible"""
        return self.is_element_visible(self.username_input)
    
    def is_signup_form_visible(self) -> bool:
        """Check if signup form is visible (should be false on login page)"""
        return False
    
    def fill_form_field(self, field_name: str, value: str) -> None:
        """Fill specific form field"""
        field_mapping = {
            'username': self.username_input,
            'password': self.password_input
        }
        
        if field_name in field_mapping:
            self.fill_input(field_mapping[field_name], value)
        else:
            raise ValueError(f"Unknown field name: {field_name}")
    
    def submit_form(self) -> None:
        """Submit the login form"""
        self.click_element(self.login_button)
    
    def clear_form(self) -> None:
        """Clear all form fields"""
        self.username_input.clear()
        self.password_input.clear()
    
    def fill_login_form(self, username: str, password: str) -> None:
        """Fill complete login form"""
        self.fill_form_field('username', username)
        self.fill_form_field('password', password)
