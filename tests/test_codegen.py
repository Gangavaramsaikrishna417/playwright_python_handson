import re
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest

@pytest.mark.testcasea
def test_amazon_codegen(page):

    page.goto("https://www.amazon.in/")
    page.get_by_role("link", name="Hello, sign in Account & Lists").click()
    page.get_by_role("textbox", name="Enter mobile number or email").click()
    page.get_by_role("textbox", name="Enter mobile number or email").fill("gangavaramsaikrishna@gmail.com")
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").press("CapsLock")
    page.get_by_role("textbox", name="Password").fill("S")
    page.get_by_role("textbox", name="Password").press("CapsLock")
    page.get_by_role("textbox", name="Password").fill("Saikrishna@1996")
    page.get_by_role("button", name="Sign in", exact=True).click()
    page.get_by_role("textbox", name="Enter OTP:").fill("495402")
    page.get_by_role("textbox", name="Enter OTP:").press("Enter")
    page.get_by_role("button", name="SAIKRISHNA Personal account").click()
    page.get_by_role("searchbox", name="Search Amazon.in").click()
    page.get_by_role("searchbox", name="Search Amazon.in").press("CapsLock")
    page.get_by_role("searchbox", name="Search Amazon.in").fill("I")
    page.get_by_role("searchbox", name="Search Amazon.in").press("CapsLock")
    page.get_by_role("searchbox", name="Search Amazon.in").fill("Iphone mobiles")
    page.get_by_role("searchbox", name="Search Amazon.in").press("Enter")
    with page.expect_popup() as page2_info:
        page.get_by_role("link", name="Sponsored Ad - Nord CE6 Lite").click()
    page2 = page2_info.value
    page2.get_by_role("button", name="Add to cart").dblclick()
    page2.locator(".a-scroller.attach-side-sheet-vertical-scroll").click()
    page2.locator("#attach-cart-info-content").get_by_role("button", name="Submit").click()
    page2.get_by_role("button", name="Delete iQOO Z11xa 5G (Titan").first.click()
    page2.get_by_role("button", name="Proceed to Buy Buy Amazon").click()
    page2.get_by_role("link", name="Continue to checkout").first.click()


