"""
Test cases for Instagram pages
https://www.instagram.com/accounts/emailsignup/
https://www.instagram.com/accounts/login/
https://www.instagram.com/
"""
import pytest
from pages.instagram_home_page import InstagramHomePage
from pages.instagram_login_page import InstagramLoginPage
from pages.instagram_signup_page import InstagramSignupPage
from config.test_config import TestConfig
from utils.test_helpers import TestHelpers


@pytest.mark.smoke
class TestInstagram:

    @pytest.mark.home
    def test_instagram_home_page_elements(self, home_page: InstagramHomePage):
        # Verify page loads correctly
        assert "Instagram" in home_page.get_page_title()
        assert TestConfig.HOME_URL == home_page.get_current_url()

        # Verify key navigation elements
        assert home_page.is_signup_link_visible(), "Signup link should be visible on home page"
        assert home_page.is_forgot_password_link_visible(), "Forgot password link should be visible on home page"

        # Verify footer elements
        assert home_page.is_meta_link_visible(), "Meta link should be visible in footer"
        assert home_page.is_about_link_visible(), "About link should be visible in footer"
        assert home_page.get_footer_links_count() >= 5, "Should have multiple footer links"

        # Verify FullHD desktop viewport
        viewport = home_page.page.viewport_size
        assert viewport[
                   "width"] == TestConfig.VIEWPORT_WIDTH, f"Expected width {TestConfig.VIEWPORT_WIDTH}, got {viewport['width']}"
        assert viewport[
                   "height"] == TestConfig.VIEWPORT_HEIGHT, f"Expected height {TestConfig.VIEWPORT_HEIGHT}, got {viewport['height']}"

        # Take screenshot for visual verification
        screenshot_path = TestHelpers.take_screenshot(home_page.page, "home_page_desktop")
        assert screenshot_path is not None


    @pytest.mark.signup
    def test_signup_page_loads_correctly(self, signup_page: InstagramSignupPage):
        # Verify page title
        assert "Instagram" in signup_page.get_page_title()

        # Verify URL
        assert TestConfig.SIGNUP_URL in signup_page.get_current_url()

        # Verify form elements are visible
        assert signup_page.is_signup_form_visible(), "Signup form should be visible"
        assert signup_page.is_element_visible(signup_page.email_input), "Email input should be visible"
        assert signup_page.is_element_visible(signup_page.full_name_input), "Full name input should be visible"
        assert signup_page.is_element_visible(signup_page.username_input), "Username input should be visible"
        assert signup_page.is_element_visible(signup_page.password_input), "Password input should be visible"
        assert signup_page.is_element_visible(signup_page.signup_button), "Signup button should be visible"

        # Verify legal links are visible
        assert signup_page.is_terms_link_visible(), "Terms link should be visible"
        assert signup_page.is_privacy_link_visible(), "Privacy link should be visible"
        assert signup_page.is_cookies_link_visible(), "Cookies link should be visible"

    @pytest.mark.login
    def test_login_page_loads_correctly(self, login_page: InstagramLoginPage):
        # Verify page title
        assert "Instagram" in login_page.get_page_title()

        # Verify URL
        assert TestConfig.LOGIN_URL in login_page.get_current_url()

        # Verify form elements are visible
        assert login_page.is_login_form_visible(), "Login form should be visible"
        assert login_page.is_element_visible(login_page.username_input), "Username input should be visible"
        assert login_page.is_element_visible(login_page.password_input), "Password input should be visible"
        assert login_page.is_element_visible(login_page.login_button), "Login button should be visible"

        # Verify additional elements
        assert login_page.is_element_visible(login_page.signup_link), "Signup link should be visible"
        assert login_page.is_element_visible(login_page.forgot_password_link), "Forgot password link should be visible"

    @pytest.mark.login
    def test_instagram_login_page_functionality(self, login_page: InstagramLoginPage):
        # Verify page loads correctly
        assert "Instagram" in login_page.get_page_title()
        assert TestConfig.LOGIN_URL in login_page.get_current_url()

        # Verify login form elements
        assert login_page.is_login_form_visible(), "Login form should be visible"
        assert login_page.is_element_visible(login_page.username_input), "Username input should be visible"
        assert login_page.is_element_visible(login_page.password_input), "Password input should be visible"
        assert login_page.is_element_visible(login_page.login_button), "Login button should be visible"

        # Verify navigation elements
        assert login_page.is_element_visible(login_page.signup_link), "Signup link should be visible"
        assert login_page.is_element_visible(login_page.forgot_password_link), "Forgot password link should be visible"

        # Test form filling functionality
        login_page.fill_login_form(
            username=TestConfig.TEST_USERNAME,
            password=TestConfig.TEST_PASSWORD
        )

        # Verify form fields are filled correctly
        assert login_page.username_input.input_value() == TestConfig.TEST_USERNAME
        assert login_page.password_input.input_value() == TestConfig.TEST_PASSWORD

        # Verify FullHD desktop viewport
        viewport = login_page.page.viewport_size
        assert viewport["width"] == TestConfig.VIEWPORT_WIDTH
        assert viewport["height"] == TestConfig.VIEWPORT_HEIGHT

        # Take screenshot for visual verification
        screenshot_path = TestHelpers.take_screenshot(login_page.page, "login_page_desktop")
        assert screenshot_path is not None

    @pytest.mark.login
    def test_like_save_comment_flow(self, feed_page):
        assert feed_page.get_posts_count() > 0, "There should be at least one post in the feed"

        # Like toggle assertion via page methods
        before_like = feed_page.get_like_state(index=0)
        feed_page.like_post(index=0)
        after_like = feed_page.get_like_state(index=0)
        assert before_like != after_like, "Like state should toggle after clicking like"

        # Save toggle assertion via page methods
        before_save = feed_page.get_save_state(index=0)
        feed_page.save_post(index=0)
        after_save = feed_page.get_save_state(index=0)
        assert before_save != after_save, "Save state should toggle after clicking save"

        # Comment flow assertion via page methods
        feed_page.comment_on_post(text="Nice post!", index=0)
        feed_page.page.wait_for_timeout(500)
        assert feed_page.get_comment_value(index=0) in ('', None), "Comment box should be cleared after submitting"

        # Open post and assert dialog visibility via page method
        feed_page.open_post(index=0)
        assert feed_page.is_dialog_visible(), "Dialog should be visible after opening a post"
        feed_page.close_dialog_if_open()
