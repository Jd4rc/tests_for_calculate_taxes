import pytest

from utils.calculate_taxes import calculate_taxes

@pytest.mark.parametrize(
    'price, tax, result',
    [
        (
            [100.0, 150.0, 200.0, 250.0, 300.0, 350.0, 400.0],
            20.0,
            [120.0, 180.0, 240.0, 300.0, 360.0, 420.0, 480.0],
        ),
        (
            [500.0, 650.0, 700.0, 850.0, 900.0, 1050.0, 1100.0],
            21.0,
            [605.0, 786.5, 847.0, 1028.5, 1089.0, 1270.5, 1331.0]
        ),
        (
            [1200.0, 1350.0, 1400.0, 1550.0, 1600.0, 1750.0, 1800.0],
            22.0,
            [1464.0, 1647.0, 1708.0, 1891.0, 1952.0, 2135.0, 2196.0]
        )

    ])
def test_calculate_taxes_with_parametrize(price, tax, result):
    assert calculate_taxes(price, tax) == result

@pytest.mark.parametrize(
    'price, tax, result',
    [
        (
            [100.0, 150.0, 200.0, 250.0, 300.0],
            0,
            [100.0, 150.0, 200.0, 250.0, 300.0]

        )
    ])
def test_calculate_taxes_with_zero_tax_rate(price, tax, result):
    assert calculate_taxes(price, tax) == result


def test_calculate_taxes_with_negative_tax_rate(base_prices_1, negative_tax_rate_1):
    with pytest.raises(ValueError) as e:
        calculate_taxes(base_prices_1, negative_tax_rate_1)

        assert str(e.value) == 'Неверный налоговый процент'

def test_calculate_taxes_with_negative_prices(negative_prices_1, base_tax_rate_1):
    with pytest.raises(ValueError) as e:
        calculate_taxes(negative_prices_1, base_tax_rate_1)

        assert str(e.value) == 'Неверная цена'

def test_calculate_taxes_with_negative_prices_and_negative_tax_rate(negative_prices_1, negative_tax_rate_1):
    with pytest.raises(ValueError) as e:
        calculate_taxes(negative_prices_1, negative_tax_rate_1)

        assert str(e.value) == 'Неверный налоговый процент'


def test_calculate_taxes_with_empty_prices(empty_prices_1, base_tax_rate_1):
    assert calculate_taxes(empty_prices_1, base_tax_rate_1) == []


def test_calculate_taxes_with_empty_prices_and_negative_tax_rate(empty_prices_1, negative_tax_rate_1):
    with pytest.raises(ValueError) as e:
        calculate_taxes(empty_prices_1, negative_tax_rate_1)

        assert str(e.value) == 'Неверный налоговый процент'


def test_calculate_taxes_with_empty_prices_and_zero_tax_rate(empty_prices_1, zero_tax_rate_1):
    assert calculate_taxes(empty_prices_1, zero_tax_rate_1) == []