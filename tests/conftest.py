import pytest

@pytest.fixture
def base_prices_1():
    return [100.0, 150.0, 200.0, 250.0, 300.0, 350.0, 400.0]

@pytest.fixture
def base_prices_2():
    return [500.0, 650.0, 700.0, 850.0, 900.0, 1050.0, 1100.0]

@pytest.fixture
def base_prices_3():
    return [1200.0, 1350.0, 1400.0, 1550.0, 1600.0, 1750.0, 1800.0]

@pytest.fixture
def base_tax_rate_1():
    return 20.0

@pytest.fixture
def base_tax_rate_2():
    return 21.0

@pytest.fixture
def base_tax_rate_3():
    return 22.0

@pytest.fixture
def negative_tax_rate_1():
    return -100.0

@pytest.fixture
def zero_tax_rate_1():
    return 0.0


@pytest.fixture
def base_return_calculate_taxes_1(base_tax_rate_1, base_prices_1):
    taxed_prices = []

    for base_price_1 in base_prices_1:
        tax = base_price_1 * base_tax_rate_1 / 100
        taxed_prices.append(base_price_1 + tax)

    return taxed_prices

@pytest.fixture
def base_return_calculate_taxes_2(base_tax_rate_2, base_prices_2):
    taxed_prices = []

    for base_price_2 in base_prices_2:
        tax = base_price_2 * base_tax_rate_2 / 100
        taxed_prices.append(base_price_2 + tax)

    return taxed_prices

@pytest.fixture
def base_return_calculate_taxes_3(base_tax_rate_3, base_prices_3):
    taxed_prices = []

    for base_price_3 in base_prices_3:
        tax = base_price_3 * base_tax_rate_3 / 100
        taxed_prices.append(base_price_3 + tax)

    return taxed_prices

@pytest.fixture
def negative_prices_1():
    return [-100.0, -150.0, 200.0, -250.0, 300.0, 350.0, 400.0]


@pytest.fixture
def empty_prices_1():
    return []

