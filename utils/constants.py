"""
Constants used across the test suite.
"""

# URLs
BASE_URL = "https://www.saucedemo.com/"
LOGIN_URL = BASE_URL
INVENTORY_URL = f"{BASE_URL}inventory.html"

# User credentials
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
LOCKED_USERNAME = "locked_out_user"
PERFORMANCE_USERNAME = "performance_glitch_user"

# Error messages
LOCKED_USER_ERROR = "Epic sadface: Sorry, this user has been locked out."
INVALID_CREDENTIALS_ERROR = "Epic sadface: Username and password do not match any user in this service"
EMPTY_USERNAME_ERROR = "Epic sadface: Username is required"
EMPTY_PASSWORD_ERROR = "Epic sadface: Password is required"
