from invoice import total_with_fee


def test_invoice_total_includes_service_fee():
    assert total_with_fee(28, 3) == 31
