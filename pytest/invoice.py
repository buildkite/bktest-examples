def total_with_fee(subtotal, fee):
    return subtotal + fee


def line_total(unit_price, quantity):
    return unit_price * quantity


def balance_due(total, payment):
    return max(0, total - payment)
