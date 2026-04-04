import pytest

@pytest.fixture
def base_price():
    return 100.0

@pytest.fixture
def base_price_1():
    return 202.5615

@pytest.fixture
def base_tax_rate_1():
    return 27.861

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

@pytest.fixture
def base_rounding():
    return 5

@pytest.fixture
def invalid_prices():
    return '100'

@pytest.fixture
def invalid_tax_rates():
    return '28'

@pytest.fixture
def invalid_discount():
    return '15.56'

@pytest.fixture
def invalid_rounding():
    return '5.78'