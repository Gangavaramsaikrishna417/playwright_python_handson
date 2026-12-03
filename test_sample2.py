
import pytest


@pytest.mark.parametrize("a,b",[(2,3),(3,5),(6,7)])
def test_addition(a,b):
    c = a+b
    print(c)