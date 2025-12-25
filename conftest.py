"""
Pytest configuration and fixtures for SauceDemo tests.
"""
import pytest
from playwright.sync_api import Page, Browser, BrowserContext
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.constants import (
    BASE_URL, VALID_PASSWORD,
    VALID_USERNAME, LOCKED_USERNAME, PERFORMANCE_USERNAME
)


# Base fixtures
@pytest.fixture(scope="function")
def browser_context(browser: Browser) -> BrowserContext:
    """Create a new browser context for each test."""
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext) -> Page:
    """Create a new page for each test."""
    page = browser_context.new_page()
    yield page
    page.close()


# Page Object fixtures
@pytest.fixture(scope="function")
def login_page(page: Page) -> LoginPage:
    """Create LoginPage instance."""
    return LoginPage(page)


@pytest.fixture(scope="function")
def inventory_page(page: Page) -> InventoryPage:
    """Create InventoryPage instance."""
    return InventoryPage(page)


# Configuration fixtures
@pytest.fixture(scope="session")
def base_url() -> str:
    """Base URL for SauceDemo application."""
    return BASE_URL


@pytest.fixture(scope="session")
def default_password() -> str:
    """Default password for all SauceDemo users."""
    return VALID_PASSWORD


# User fixtures with parametrization
@pytest.fixture(params=[
    ("standard_user", VALID_PASSWORD),
    ("locked_out_user", VALID_PASSWORD),
    ("performance_glitch_user", VALID_PASSWORD),
    ("problem_user", VALID_PASSWORD),
    ("error_user", VALID_PASSWORD),
    ("visual_user", VALID_PASSWORD)
], ids=["standard", "locked", "performance", "problem", "error", "visual"])
def user_credentials(request) -> tuple[str, str]:
    """Parametrized fixture for different user credentials."""
    return request.param


@pytest.fixture(scope="function")
def standard_user(default_password: str) -> tuple[str, str]:
    """Standard user credentials."""
    return VALID_USERNAME, default_password


@pytest.fixture(scope="function")
def locked_user(default_password: str) -> tuple[str, str]:
    """Locked out user credentials."""
    return LOCKED_USERNAME, default_password


@pytest.fixture(scope="function")
def performance_user(default_password: str) -> tuple[str, str]:
    """Performance glitch user credentials."""
    return PERFORMANCE_USERNAME, default_password


# Authentication fixtures
@pytest.fixture(scope="function")
def authenticated_page(page: Page, login_page: LoginPage, standard_user: tuple[str, str]) -> Page:
    """Create a page with authenticated standard user."""
    username, password = standard_user
    login_page.navigate_to(BASE_URL)
    login_page.login(username, password)
    return page


@pytest.fixture(scope="function")
def authenticated_inventory_page(authenticated_page: Page) -> InventoryPage:
    """Create InventoryPage instance for authenticated session."""
    return InventoryPage(authenticated_page)


# Utility fixtures for common test setup
@pytest.fixture(scope="function")
def login_with_user(login_page: LoginPage):
    """Factory fixture to login with specific user."""
    def _login(username: str, password: str = VALID_PASSWORD):
        login_page.navigate_to(BASE_URL)
        login_page.login(username, password)
        return login_page.page
    return _login
