"""
Login page object model for SauceDemo application.
"""
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the login page of SauceDemo."""

    # Page locators using data-test attributes (more stable than IDs)
    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ERROR_MESSAGE = "[data-test='error']"

    def __init__(self, page):
        super().__init__(page)

    def enter_username(self, username: str) -> None:
        """Enter username in the username field."""
        self.page.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        """Enter password in the password field."""
        self.page.fill(self.PASSWORD_INPUT, password)

    def click_login_button(self) -> None:
        """Click the login button."""
        self.page.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        """Perform login with given credentials."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def get_error_message(self) -> str:
        """Get the error message text if present."""
        try:
            return self.page.locator(self.ERROR_MESSAGE).text_content()
        except Exception:
            return ""

    def is_error_message_visible(self) -> bool:
        """Check if error message is visible."""
        return self.is_element_visible(self.ERROR_MESSAGE)

    def is_login_form_visible(self) -> bool:
        """Check if login form elements are visible."""
        return (
            self.is_element_visible(self.USERNAME_INPUT) and
            self.is_element_visible(self.PASSWORD_INPUT) and
            self.is_element_visible(self.LOGIN_BUTTON)
        )
