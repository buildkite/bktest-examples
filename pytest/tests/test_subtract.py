from invoice import balance_due


class TestInvoiceBalance:
    def test_invoice_balance_reduces_after_partial_payment(self):
        assert balance_due(30, 12) == 18

    def test_invoice_balance_stays_at_zero_after_overpayment(self):
        assert balance_due(30, 35) == 0
