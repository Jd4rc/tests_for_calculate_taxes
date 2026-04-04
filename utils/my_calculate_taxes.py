def calculate_taxes(
        price: float | int,
        tax_rate: float | int,
        discount: int | float = 0,
        rounding: int | float= 2
) -> float | int:
    if not isinstance(price, float | int):
        raise TypeError
    elif not isinstance(tax_rate, float | int):
        raise TypeError
    elif not isinstance(discount, float | int):
        raise TypeError
    elif not isinstance(rounding, int | float):
        raise TypeError
    elif price < 0:
        raise ValueError('Неверная цена')
    elif tax_rate < 0 or tax_rate >= 100:
        raise ValueError('Неверный налоговый процент')
    return  round(price + (price * tax_rate / 100) - ((price + (price * tax_rate / 100)) * discount / 100), rounding)