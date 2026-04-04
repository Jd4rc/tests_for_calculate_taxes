def calculate_taxes(price: float, tax_rate: float, discount: int = 0, rounding: int = 2) -> float:
    if price < 0:
        raise ValueError('Неверная цена')
    elif tax_rate < 0 or tax_rate >= 100:
        raise ValueError('Неверный налоговый процент')
    return  round(price + (price * tax_rate / 100) - ((price + (price * tax_rate / 100)) * discount / 100), rounding)