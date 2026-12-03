
import pytest


@pytest.fixture(scope="session")
def precondition():
    print("loginpage")

@pytest.fixture()
def precondition1():
    print("dashboard_page")

def test_m2(precondition,precondition1):
    print("test_m2")

def test_m3(precondition,precondition1):
    print("test_m3")



