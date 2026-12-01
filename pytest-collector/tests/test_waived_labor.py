from repair_invoice import total_with_labor


def test_charges_only_for_parts_when_repair_labor_is_free():
    assert total_with_labor(28, 0) == 28
