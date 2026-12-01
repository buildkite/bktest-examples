from repair_invoice import part_total


def test_charges_the_unit_price_for_one_replacement_spar():
    assert part_total(12, 1) == 12
