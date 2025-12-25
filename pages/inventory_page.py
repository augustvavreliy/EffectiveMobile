"""
Inventory page object model for SauceDemo application.
"""
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page object for the inventory/products page after successful login."""

    # Page locators using data-test attributes (more stable than CSS classes)
    INVENTORY_CONTAINER = "[data-test='inventory-container']"
    INVENTORY_ITEM = "[data-test='inventory-item']"
    SHOPPING_CART_BADGE = "[data-test='shopping-cart-badge']"

    def __init__(self, page):
        super().__init__(page)

    def is_inventory_loaded(self) -> bool:
        """Check if inventory page is loaded with products."""
        return self.is_element_visible(self.INVENTORY_CONTAINER)

    def get_inventory_items_count(self) -> int:
        """Get the number of inventory items displayed."""
        return len(self.page.locator(self.INVENTORY_ITEM).all())

    def is_on_inventory_page(self) -> bool:
        """Check if we are on the inventory page by URL."""
        return "/inventory.html" in self.get_current_url()
