import loan_ledger as ll
import unittest

class TestLoanLedger(unittest.TestCase):
    def setUp(self):
        # print("setup")
        self.ledger = ll.LoanLedger()

    def test_get_balance(self):
        self.ledger.add_transaction("L001", "DISBURSEMENT", 1000)
        self.ledger.add_transaction("L001", "REPAYMENT", 300)
        self.ledger.add_transaction("L001", "DISBURSEMENT", 500)

        balance = self.ledger.get_balance("L001")
        self.assertEqual(balance, 1200)

    def test_borrowers(self):
        self.ledger.register_loan("L001", "B100", credit_limit=50000)
        self.ledger.register_loan("L002", "B100", credit_limit=50000)
        self.ledger.register_loan("L003", "B200", credit_limit=50000)
        # Add transactions
        self.ledger.add_transaction("L001", "DISBURSEMENT", 1000) # B100
        self.ledger.add_transaction("L001", "REPAYMENT", 200) # B100
        self.ledger.add_transaction("L002", "DISBURSEMENT", 500) # B100
        self.ledger.add_transaction("L003", "DISBURSEMENT", 2000) # B200

        balance_l1 = self.ledger.get_balance("L001") # Expected: 800
        balance_l2 = self.ledger.get_balance("L002") # Expected: 500
        self.assertEqual(balance_l1,800)
        self.assertEqual(balance_l2,500)
        exposure_b1 = self.ledger.get_borrower_exposure("B100") # Expected: 1300 (800 + 500)
        exposure_b2 = self.ledger.get_borrower_exposure("B200") # Expected: 2000
        self.assertEqual(exposure_b1,1300)
        self.assertEqual(exposure_b2,2000)

    def test_borrower_credit(self):
        self.ledger.register_loan("L001", "B100", credit_limit=5000)
        self.ledger.register_loan("L002", "B100", credit_limit=5000) # Same limit applies to borrower
        self.ledger.add_transaction("L001", "DISBURSEMENT", 3000) # OK: exposure = 3000
        self.ledger.add_transaction("L002", "DISBURSEMENT", 1500) # OK: exposure = 4500
        with self.assertRaises(ValueError):
            self.ledger.add_transaction("L001", "DISBURSEMENT", 1000)
        # Repayments should work
        self.ledger.add_transaction("L001", "REPAYMENT", 500) # OK: exposure now 4000
        self.ledger.add_transaction("L002", "DISBURSEMENT", 800) # OK: exposure now 4800
        self.assertEqual(self.ledger.get_available_credit("B100"),200)
    

if __name__ == "__main__":
    unittest.main()