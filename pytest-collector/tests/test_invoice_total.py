from repair_invoice import total_with_labor


def test_adds_parts_and_labor_to_the_kite_repair_total():
    assert total_with_labor(28, 3) == 31
