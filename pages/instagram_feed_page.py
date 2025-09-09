"""
Instagram Authorized Feed Page Object Model
"""
from playwright.sync_api import Page, Locator

from config.test_config import TestConfig
from .base_page import BasePage


class InstagramFeedPage(BasePage):

    def __init__(self, page: Page):
        self.posts = page.locator('article')
        self._like_button_selector = 'button[aria-label="Like"], button[aria-label="Unlike"]'
        self._comment_button_selector = 'button[aria-label="Comment"]'
        self._save_button_selector = 'button[aria-label="Save"], button[aria-label="Unsave"]'
        self._comment_textarea_selector = 'form textarea[aria-label="Add a comment…" i]'
        self._post_media_selector = 'div[role="button"] img, video'
        super().__init__(page)

    def _validate_page(self) -> None:
        self.page.wait_for_url(TestConfig.BASE_URL, timeout=15000)
        # Wait for at least one post in the feed (authorized users only)
        self.page.wait_for_selector('article', timeout=15000)

    def get_page_title(self) -> str:
        return self.page.title()

    def _get_post(self, index: int = 0) -> Locator:
        return self.posts.nth(index)

    def get_posts_count(self) -> int:
        return self.posts.count()

    def get_like_state(self, index: int = 0) -> str:
        post = self._get_post(index)
        like_button = post.locator(self._like_button_selector).first
        like_button.wait_for(state="visible", timeout=5000)
        return like_button.get_attribute('aria-label') or ""

    def get_save_state(self, index: int = 0) -> str:
        post = self._get_post(index)
        save_button = post.locator(self._save_button_selector).first
        save_button.wait_for(state="visible", timeout=5000)
        return save_button.get_attribute('aria-label') or ""

    def get_comment_value(self, index: int = 0) -> str:
        post = self._get_post(index)
        textarea = post.locator(self._comment_textarea_selector).first
        return textarea.input_value() if textarea.count() else ""

    def is_dialog_visible(self) -> bool:
        dialog = self.page.locator('div[role="dialog"]').first
        try:
            dialog.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return dialog.is_visible() if dialog.count() else False

    def close_dialog_if_open(self) -> None:
        try:
            self.page.locator('div[role="dialog"] button[aria-label="Close"]').first.click()
        except Exception:
            pass

    def like_post(self, index: int = 0) -> None:
        """Toggle like on a post by index (default: first post)."""
        post = self._get_post(index)
        like_button = post.locator(self._like_button_selector)
        like_button.first.wait_for(state="visible", timeout=5000)
        like_button.first.click()

    def save_post(self, index: int = 0) -> None:
        """Toggle save on a post by index (default: first post)."""
        post = self._get_post(index)
        save_button = post.locator(self._save_button_selector)
        save_button.first.wait_for(state="visible", timeout=5000)
        save_button.first.click()

    def comment_on_post(self, text: str, index: int = 0) -> None:
        """Add a comment to a post (opens comment box if needed)."""
        post = self._get_post(index)
        # Try to focus the comment box via comment button if textarea not visible
        textarea = post.locator(self._comment_textarea_selector)
        if not self.is_element_visible(textarea, timeout=2000):
            comment_button = post.locator(self._comment_button_selector)
            comment_button.first.click()
        textarea = post.locator(self._comment_textarea_selector)
        textarea.first.wait_for(state="visible", timeout=5000)
        textarea.first.fill(text)
        # Submit by pressing Enter
        textarea.first.press("Enter")

    def open_post(self, index: int = 0) -> None:
        """Open the post media to view details (e.g., modal view)."""
        post = self._get_post(index)
        media = post.locator(self._post_media_selector)
        media.first.wait_for(state="visible", timeout=5000)
        media.first.click()
        # Wait for a dialog/modal to appear (best-effort)
        self.page.wait_for_selector('div[role="dialog"]', timeout=5000)
