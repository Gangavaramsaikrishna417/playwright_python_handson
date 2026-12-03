import pytest


@pytest.fixture(scope="function")
def loginpage(page):
      
      page.goto("https://www.amazon.in/")
      page.wait_for_timeout(4000)


@pytest.fixture(scope="function")
def emailogin(page):
      
      page.goto("https://amazon.in")
      page.get_by_role("link", name="Hello, sign in Account & Lists").click()
      page.get_by_role("textbox", name="Enter mobile number or email").click()