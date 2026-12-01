def total_with_labor(parts, labor):
    return parts + labor


def part_total(unit_price, quantity):
    return unit_price * quantity


def balance_due(total, payment):
    return max(0, total - payment)
