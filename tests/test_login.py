"""
Тесты авторизации для приложения SauceDemo.
"""
import allure
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.constants import (
    BASE_URL, LOGIN_URL, INVENTORY_URL,
    VALID_USERNAME, VALID_PASSWORD,
    LOCKED_USERNAME, PERFORMANCE_USERNAME,
    LOCKED_USER_ERROR, INVALID_CREDENTIALS_ERROR,
    EMPTY_USERNAME_ERROR, EMPTY_PASSWORD_ERROR
)


@allure.feature("Авторизация")
@allure.story("Успешная авторизация")
@allure.title("Успешная авторизация с валидными данными")
def test_successful_login(login_page: LoginPage, inventory_page: InventoryPage):
    """Тест успешной авторизации с валидными учетными данными."""
    with allure.step("Перейти на страницу входа"):
        login_page.navigate_to(LOGIN_URL)

    with allure.step("Проверить, что форма входа отображается"):
        assert login_page.is_login_form_visible(), "Форма входа должна быть видна"

    with allure.step("Выполнить вход с валидными учетными данными"):
        login_page.login(VALID_USERNAME, VALID_PASSWORD)

    with allure.step("Проверить успешный переход на страницу товаров"):
        inventory_page.wait_for_load_state()
        assert inventory_page.is_on_inventory_page(), "Должны быть на странице товаров"
        assert inventory_page.is_inventory_loaded(), "Товары должны быть загружены"
        assert inventory_page.get_inventory_items_count() > 0, "Должны быть товары"


@allure.feature("Авторизация")
@allure.story("Неверный пароль")
@allure.title("Авторизация с неверным паролем")
def test_invalid_password(login_page: LoginPage):
    """Тест авторизации с неверным паролем."""
    with allure.step("Перейти на страницу входа"):
        login_page.navigate_to(LOGIN_URL)

    with allure.step("Попытаться войти с неверным паролем"):
        login_page.login(VALID_USERNAME, "wrong_password")

    with allure.step("Проверить, что отображается сообщение об ошибке"):
        assert login_page.is_error_message_visible(), "Сообщение об ошибке должно быть видно"
        error_text = login_page.get_error_message()
        assert INVALID_CREDENTIALS_ERROR in error_text, f"Ожидалось сообщение об ошибке, получено: {error_text}"

    with allure.step("Проверить, что остались на странице входа"):
        assert LOGIN_URL in login_page.get_current_url(), "Должны остаться на странице входа"


@allure.feature("Авторизация")
@allure.story("Заблокированный пользователь")
@allure.title("Авторизация заблокированным пользователем")
def test_locked_user_login(login_page: LoginPage):
    """Тест авторизации заблокированным пользователем."""
    with allure.step("Перейти на страницу входа"):
        login_page.navigate_to(LOGIN_URL)

    with allure.step("Попытаться войти заблокированным пользователем"):
        login_page.login(LOCKED_USERNAME, VALID_PASSWORD)

    with allure.step("Проверить сообщение об ошибке для заблокированного пользователя"):
        assert login_page.is_error_message_visible(), "Сообщение об ошибке должно быть видно"
        error_text = login_page.get_error_message()
        assert LOCKED_USER_ERROR in error_text, f"Ожидалась ошибка блокировки, получено: {error_text}"

    with allure.step("Проверить, что остались на странице входа"):
        assert LOGIN_URL in login_page.get_current_url(), "Должны остаться на странице входа"


@allure.feature("Авторизация")
@allure.story("Пустые поля")
@allure.title("Авторизация с пустыми полями")
def test_empty_fields_login(login_page: LoginPage):
    """Тест авторизации с пустыми полями логина и пароля."""
    with allure.step("Перейти на страницу входа"):
        login_page.navigate_to(LOGIN_URL)

    with allure.step("Попытаться войти с пустыми полями"):
        login_page.click_login_button()

    with allure.step("Проверить сообщение об ошибке для пустого имени пользователя"):
        assert login_page.is_error_message_visible(), "Сообщение об ошибке должно быть видно"
        error_text = login_page.get_error_message()
        assert EMPTY_USERNAME_ERROR in error_text, f"Ожидалась ошибка обязательного поля, получено: {error_text}"

    with allure.step("Проверить, что остались на странице входа"):
        assert LOGIN_URL in login_page.get_current_url(), "Должны остаться на странице входа"


@allure.feature("Авторизация")
@allure.story("Пользователь с задержками")
@allure.title("Авторизация пользователем с задержками производительности")
def test_performance_user_login(login_page: LoginPage, inventory_page: InventoryPage):
    """Тест авторизации пользователем с проблемами производительности."""
    with allure.step("Перейти на страницу входа"):
        login_page.navigate_to(LOGIN_URL)

    with allure.step("Выполнить вход пользователем с задержками"):
        login_page.login(PERFORMANCE_USERNAME, VALID_PASSWORD)

    with allure.step("Подождать загрузки страницы товаров (учитывая возможные задержки)"):
        # Ждем дольше для пользователя с проблемами производительности
        inventory_page.page.wait_for_timeout(3000)  # Ждем 3 секунды для возможных задержек
        inventory_page.wait_for_load_state()

    with allure.step("Проверить успешный переход на страницу товаров несмотря на задержки"):
        assert inventory_page.is_on_inventory_page(), "Должны быть на странице товаров"
        assert inventory_page.is_inventory_loaded(), "Товары должны быть загружены"
        assert inventory_page.get_inventory_items_count() > 0, "Должны быть товары"
