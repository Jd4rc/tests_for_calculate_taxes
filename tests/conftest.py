import pytest

@pytest.fixture
def base_price():
    return 100.0

@pytest.fixture
def base_tax_rate():
    return 20.0

@pytest.fixture
def no_positive_price():
    return -100.0

@pytest.fixture
def negative_tax_rate():
    return -20.0

@pytest.fixture
def hundred_tax_rate():
    return 100.0

@pytest.fixture
def more_than_hundred_tax_rate():
    return 120.0

@pytest.fixture
def base_discount():
    return 15
