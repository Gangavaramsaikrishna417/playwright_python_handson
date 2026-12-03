from playwright.sync_api import sync_playwright,expect

import pytest
import getpass




@pytest.mark.userlogin
def test_codetest(page):
    page.goto("https://amazon.in")
    page.get_by_role("link", name="Hello, sign in Account & Lists").click()
    email = input("Enter Email:")
    page.locator("#ap_email_login").fill(email)
    page.get_by_role("button", name="Continue").click()
    password = getpass.getpass("Enter password:")
    page.locator("#ap_password").fill(password)
    page.locator("#signInSubmit").click()
    otp = getpass.getpass("Enter otp:")
    page.locator("//input[@name='otpCode']").fill(otp)
    page.locator("//input[@name='mfaSubmit']").click()
    
    page.wait_for_load_state(state='load')
    expect(page.locator("//form[@name='site-search']")).to_be_visible()
    page.locator("//form[@name='site-search']").fill("Mobiles")
    page.locator("//form[@name='site-search']").press("Enter")
    page.wait_for_timeout(5000)