import pytest

from invoice import line_total


def test_invoice_line_total_for_multiple_items():
    assert line_total(12, 3) == 36


@pytest.mark.skip(reason="Bulk discounts are not implemented")
def test_invoice_line_total_with_bulk_discount():
    assert line_total(12, 10) == 108
