"""
Test helper utilities
"""
import os
import time
from playwright.sync_api import Page
from config.test_config import TestConfig


class TestHelpers:
    """Helper class for test utilities"""
    
    @staticmethod
    def create_directories() -> None:
        """Create necessary directories for tests"""
        directories = [
            TestConfig.SCREENSHOT_DIR,
            TestConfig.REPORT_DIR
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    @staticmethod
    def generate_timestamp() -> str:
        """Generate timestamp for unique naming"""
        return str(int(time.time()))
    
    @staticmethod
    def take_screenshot(page: Page, test_name: str) -> str:
        """Take screenshot with timestamp"""
        timestamp = TestHelpers.generate_timestamp()
        filename = f"{test_name}_{timestamp}.png"
        filepath = os.path.join(TestConfig.SCREENSHOT_DIR, filename)
        page.screenshot(path=filepath)
        return filepath