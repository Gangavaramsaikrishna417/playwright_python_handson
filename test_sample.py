import pytest

@pytest.mark.smoke
@pytest.mark.skip
def test_sum1():
    print("This is sample test case1")

def test_sum2():
    print("This is sample test case2")

@pytest.mark.sum4
@pytest.mark.smoke
def test_sum3():
    l1 = [1,2,3]
    print(l1[4])
    