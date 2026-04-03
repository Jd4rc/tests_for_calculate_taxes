def calculate_taxes(price: float, tax_rate: float) -> float:
    if price < 0:
        raise ValueError('Неверная цена')
    elif tax_rate < 0 or tax_rate >= 100:
        raise ValueError('Неверный налоговый процент')
    return price + (price * tax_rate / 100)