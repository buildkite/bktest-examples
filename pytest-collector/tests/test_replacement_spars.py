import pytest

from repair_invoice import part_total


def test_charges_for_each_replacement_spar():
    assert part_total(12, 3) == 36


@pytest.mark.skip(reason="The supplier has not set the bulk rate for replacement spars")
def test_discounts_ten_replacement_spars():
    assert part_total(12, 10) == 108
