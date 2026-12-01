from repair_invoice import balance_due


class TestKiteRepairBalance:
    def test_deducts_the_deposit_from_the_repair_balance(self):
        assert balance_due(30, 12) == 18

    def test_keeps_the_repair_balance_at_zero_after_overpayment(self):
        assert balance_due(30, 35) == 0
