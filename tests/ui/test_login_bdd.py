
from pytest_bdd import scenarios, given, when, then, parsers
from playwright.sync_api import Page, expect

# Load scenarios from the feature file
scenarios("../features/login.feature")


@given("I am on the login page")
def open_login(page: Page):
    page.goto("https://www.saucedemo.com/")


@when(parsers.parse(
    'I log in as "{user}" with password "{pwd}"'
))
def do_login(page: Page, user, pwd):
    page.fill("#user-name", user)
    page.fill("#password", pwd)
    page.click("#login-button")


@then("I should see the products page")
def see_products(page: Page):
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


@then(parsers.parse('I should see the error "{msg}"'))
def see_error(page: Page, msg):
    expect(
        page.locator('[data-test="error"]')
    ).to_contain_text(msg)
