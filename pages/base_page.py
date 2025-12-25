"""
Base page class with common functionality for all pages.
"""
from playwright.sync_api import Page


class BasePage:
    """Base class for all page objects."""

    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str) -> None:
        """Navigate to specified URL."""
        self.page.goto(url)

    def get_current_url(self) -> str:
        """Get current page URL."""
        return self.page.url

    def wait_for_load_state(self, state: str = "networkidle") -> None:
        """Wait for page to reach specified load state."""
        self.page.wait_for_load_state(state)

    def is_element_visible(self, selector: str) -> bool:
        """Check if element is visible on the page."""
        try:
            return self.page.locator(selector).is_visible()
        except Exception:
            return False
