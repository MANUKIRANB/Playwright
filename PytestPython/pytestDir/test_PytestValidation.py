import pytest

@pytest.fixture
def prework():
    print("Prework fixture executed")

def test_Intellitest(prework):

    print("My first pytest test")

@pytest.mark.skip()
def test_Intellitest2(prework):
    print("My second pytest test")

@pytest.mark.smoke
def test_Intellitest3(prework):
    print("My smoke test pytest test")