
import pytest
from playwright.sync_api import Page, expect


@pytest.fixture
def logged_in(page: Page):
    page.goto("/")

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()

    return page


def test_valid_login(logged_in: Page):
    expect(logged_in).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


def test_add_to_cart(logged_in: Page):
    logged_in.locator(
        "#add-to-cart-sauce-labs-backpack"
    ).click()

    expect(
        logged_in.locator(".shopping_cart_badge")
    ).to_have_text("1")


def test_checkout_flow(logged_in: Page):
    logged_in.locator(
        "#add-to-cart-sauce-labs-backpack"
    ).click()

    logged_in.locator(".shopping_cart_link").click()
    logged_in.locator("#checkout").click()

    logged_in.locator("#first-name").fill("Rijan")
    logged_in.locator("#last-name").fill("Maharjan")
    logged_in.locator("#postal-code").fill("44600")

    logged_in.locator("#continue").click()
    logged_in.locator("#finish").click()

    expect(
        logged_in.locator(".complete-header")
    ).to_have_text("Thank you for your order!")
