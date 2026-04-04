import pytest
from utils.my_calculate_taxes import calculate_taxes

def test_my_calculate_taxes_with_no_positive_price(no_positive_price, base_tax_rate):
    with pytest.raises(ValueError):
        calculate_taxes(no_positive_price, base_tax_rate)

def test_my_calculate_taxes_with_negative_tax_rate(base_price, negative_tax_rate):
    with pytest.raises(ValueError):
        calculate_taxes(base_price, negative_tax_rate)

def test_my_calculate_taxes_with_hundred_tax_rate(base_price, hundred_tax_rate):
    with pytest.raises(ValueError):
        calculate_taxes(base_price, hundred_tax_rate)

def test_my_calculate_taxes_with_more_than_hundred_tax_rate(base_price, more_than_hundred_tax_rate):
    with pytest.raises(ValueError):
        calculate_taxes(base_price, more_than_hundred_tax_rate)


@pytest.mark.parametrize('price, tax_rate, result', [
    (100.0, 10.0, 110.0),
    (50.0, 5.0, 52.5),
    (200.0, 30.0, 260.0),
    (500.0, 27.0, 635.0)
])
def test_my_calculate_taxes(price, tax_rate, result):
    assert calculate_taxes(price, tax_rate) == result

def test_my_calculate_taxes_with_discount(base_price, base_tax_rate, base_discount):
    assert calculate_taxes(base_price, base_tax_rate, base_discount) == 102.0

def test_my_calculate_taxes_with_zero_discount(base_price, base_tax_rate):
    assert calculate_taxes(base_price, base_tax_rate) == 120.0


def test_my_calculate_taxes_with_default_rounding(base_price_1, base_tax_rate_1):
    assert calculate_taxes(base_price_1, base_tax_rate_1) == 259.0

def test_my_calculate_taxes_with_invalid_data_type_prices(invalid_prices, base_tax_rate_1, base_discount, base_rounding):
    with pytest.raises(TypeError):
        calculate_taxes(invalid_prices, base_tax_rate_1, base_discount, base_rounding)

def test_my_calculate_taxes_with_invalid_data_type_tax(base_price_1,  invalid_tax_rates, base_discount, base_rounding):
    with pytest.raises(TypeError):
        calculate_taxes(base_price_1, invalid_tax_rates, base_discount, base_rounding)

def test_my_calculate_taxes_with_invalid_data_type_discount(base_price_1,  base_tax_rate, invalid_discount, base_rounding):
    with pytest.raises(TypeError):
        calculate_taxes(base_price_1, base_tax_rate, invalid_discount, base_rounding)


def test_my_calculate_taxes_with_invalid_data_type_rounding(base_price_1, base_tax_rate, base_discount, invalid_rounding):
    with pytest.raises(TypeError):
        calculate_taxes(base_price_1, base_tax_rate, base_discount, invalid_rounding)
