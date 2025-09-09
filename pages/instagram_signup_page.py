"""
Instagram Signup Page Object Model
"""
from playwright.sync_api import Page
from .base_page import BasePage
from .page_interface import AuthenticationPageInterface, FormPageInterface


class InstagramSignupPage(BasePage, AuthenticationPageInterface, FormPageInterface):

    def __init__(self, page: Page):
        # Initialize locators first
        self.email_input = page.locator('input[name="emailOrPhone"]')
        self.full_name_input = page.locator('input[name="fullName"]')
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.signup_button = page.locator('button[type="submit"]')
        self.terms_link = page.locator('a[href="/about/legal/terms/"]')
        self.privacy_link = page.locator('a[href="/about/legal/privacy/"]')
        self.cookies_link = page.locator('a[href="/about/legal/cookies/"]')

        # Call parent constructor
        super().__init__(page)
    
    def _validate_page(self) -> None:
        """Validate that we're on the signup page"""
        self.page.wait_for_url("**/accounts/emailsignup/**", timeout=10000)
        self.email_input.wait_for(state="visible", timeout=5000)
    
    def get_page_title(self) -> str:
        """Get the page title"""
        return self.page.title()
    
    def is_signup_form_visible(self) -> bool:
        """Check if signup form is visible"""
        return self.is_element_visible(self.email_input)
    
    def is_login_form_visible(self) -> bool:
        """Check if login form is visible (should be false on signup page)"""
        return False
    
    def fill_form_field(self, field_name: str, value: str) -> None:
        """Fill specific form field"""
        field_mapping = {
            'email': self.email_input,
            'full_name': self.full_name_input,
            'username': self.username_input,
            'password': self.password_input
        }
        
        if field_name in field_mapping:
            self.fill_input(field_mapping[field_name], value)
        else:
            raise ValueError(f"Unknown field name: {field_name}")
    
    def submit_form(self) -> None:
        """Submit the signup form"""
        self.click_element(self.signup_button)
    
    def clear_form(self) -> None:
        """Clear all form fields"""
        self.email_input.clear()
        self.full_name_input.clear()
        self.username_input.clear()
        self.password_input.clear()

    def is_terms_link_visible(self) -> bool:
        """Check if terms link is visible"""
        return self.is_element_visible(self.terms_link)
    
    def is_privacy_link_visible(self) -> bool:
        """Check if privacy link is visible"""
        return self.is_element_visible(self.privacy_link)
    
    def is_cookies_link_visible(self) -> bool:
        """Check if cookies link is visible"""
        return self.is_element_visible(self.cookies_link)

