from playwright.sync_api import sync_playwright, expect
import pytest

@pytest.mark.loginpage
def test_searchmobiles(page,loginpage):
    expect(page.locator('//input[@placeholder="Search Amazon.in"]')).to_be_visible
    page.locator('//input[@placeholder="Search Amazon.in"]').fill("Mobiles")
    page.locator('//input[@placeholder="Search Amazon.in"]').press("Enter")
    page.wait_for_timeout(5000)
    