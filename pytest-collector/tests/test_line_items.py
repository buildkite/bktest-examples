from invoice import line_total


def test_invoice_line_total_for_a_single_item():
    assert line_total(12, 1) == 12
