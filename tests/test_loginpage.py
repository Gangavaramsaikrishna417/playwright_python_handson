from playwright.sync_api import sync_playwright
import pytest

@pytest.mark.loginpage1
def test_loginpage(page,emailogin):
    page.locator("//input[@name='email']").fill("gangavaramsaikrishna@gmail.com")
    page.wait_for_timeout(4000)
    page.locator("//input[@class='a-button-input']").click()
    page.locator("#ap_password").fill("Saikrishna@1996")
    page.locator(".a-button-input").click()
    otp = input("Please enter otp: ")
    page.locator("#auth-mfa-otpcode").fill(otp)
    page.wait_for_timeout(4000)
    page.get_by_text("Cancel").click()
    page.locator("#auth-signin-button").click()
    page.locator("(//input[@class='nav-input nav-progressive-attribute'])[1]")
    products = page.locator("//input[@class='nav-input nav-progressive-attribute'])[1]")
    third_product = products.nth(2)

    print("Third product:", third_product.inner_text()[:200])
