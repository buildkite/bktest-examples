from invoice import total_with_fee


def test_invoice_total_without_a_service_fee():
    assert total_with_fee(28, 0) == 28
