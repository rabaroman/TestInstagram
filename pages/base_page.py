"""
Base Page class implementing Page Object Model pattern
Following SOLID principles - Single Responsibility and Open/Closed
"""
from abc import ABC, abstractmethod
from playwright.sync_api import Page, Locator


class BasePage(ABC):

    def __init__(self, page: Page):
        self.page = page
        self._validate_page()
    
    @abstractmethod
    def _validate_page(self) -> None:
        """Validate that we're on the correct page"""
        pass
    
    @abstractmethod
    def get_page_title(self) -> str:
        """Get the page title"""
        pass

    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.page.url
    
    def is_element_visible(self, locator: Locator, timeout: int = 5000) -> bool:
        """Check if element is visible"""
        try:
            locator.wait_for(state="visible", timeout=timeout)
            return True
        except:
            return False

    def click_element(self, locator: Locator, timeout: int = 5000) -> None:
        """Click element with wait"""
        locator.wait_for(state="visible", timeout=timeout)
        locator.click()
    
    def fill_input(self, locator: Locator, text: str, timeout: int = 5000) -> None:
        """Fill input field with text"""
        locator.wait_for(state="visible", timeout=timeout)
        locator.clear()
        locator.fill(text)
