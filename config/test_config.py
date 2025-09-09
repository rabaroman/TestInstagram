"""
Test configuration settings
"""
from dataclasses import dataclass
from typing import Dict, Any
import os


@dataclass
class TestConfig:

    # Browser settings
    BROWSER: str = "chromium"
    HEADLESS: bool = False
    VIEWPORT_WIDTH: int = 1920
    VIEWPORT_HEIGHT: int = 1080
    
    # Timeouts
    DEFAULT_TIMEOUT: int = 30000
    ELEMENT_TIMEOUT: int = 5000
    NAVIGATION_TIMEOUT: int = 10000
    
    # URLs
    BASE_URL: str = "https://www.instagram.com/"
    SIGNUP_URL: str = "https://www.instagram.com/accounts/emailsignup/"
    LOGIN_URL: str = "https://www.instagram.com/accounts/login/"
    HOME_URL: str = "https://www.instagram.com/"
    
    # Test data
    TEST_EMAIL: str = "test@example.com"
    TEST_FULL_NAME: str = "Test User"
    TEST_USERNAME: str = "testuser123"
    TEST_PASSWORD: str = "TestPassword123!"
    
    # Screenshots
    SCREENSHOT_DIR: str = "screenshots"
    
    # Reports
    REPORT_DIR: str = "reports"
    
    # Auth/session
    STORAGE_STATE_PATH: str = "auth.json"

    # Optional credentials via environment variables
    # Set INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD in your environment to enable auto-login
    @staticmethod
    def get_username() -> str:
        return os.environ.get("INSTAGRAM_USERNAME", "")

    @staticmethod
    def get_password() -> str:
        return os.environ.get("INSTAGRAM_PASSWORD", "")
    
    def get_browser_context_options(self) -> Dict[str, Any]:
        """Get browser context options for Playwright"""
        return {
            "viewport": {
                "width": self.VIEWPORT_WIDTH,
                "height": self.VIEWPORT_HEIGHT
            },
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    
    def get_browser_launch_options(self) -> Dict[str, Any]:
        """Get browser launch options for Playwright"""
        return {
            "headless": self.HEADLESS,
            "args": [
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--disable-web-security",
                "--disable-features=VizDisplayCompositor"
            ]
        }
