class LoanLedger():
    def __init__(self):
        self.loans = {}
        self.borrowers = {}

    def register_loan(self, loan_id, borrower_id, credit_limit=0):
        if loan_id not in self.loans:
            self.loans[loan_id] = 0
        
        if borrower_id not in self.borrowers:
            self.borrowers[borrower_id] = ([],credit_limit)

        self.borrowers[borrower_id][0].append(loan_id)

    def add_transaction(self, loan_id, transaction_code, amount):
        if amount < 0:
            raise ValueError("Amount can't be negative")
        
        if loan_id not in self.loans:
            # print("loan doesn't exist, creating one")
            self.loans[loan_id] = 0

        borrower_id = self.get_borrower(loan_id)
        if borrower_id in self.borrowers:
            current_borrower_exposure = self.get_borrower_exposure(borrower_id)
            credit_limit = self.borrowers[borrower_id][1]
        else:
            current_borrower_exposure = 0
            credit_limit = 50000

        if transaction_code == "DISBURSEMENT":
            if (current_borrower_exposure + amount) > credit_limit:
                raise ValueError("Would exceed 5000")
            else:
                self.loans[loan_id] += amount
        elif transaction_code == "REPAYMENT":
            self.loans[loan_id] -= amount


    def get_balance(self, loan_id):
        return self.loans[loan_id]
    
    def get_borrower_exposure(self, borrower_id):
        loans = self.borrowers[borrower_id][0]
        exposure = 0
        
        for loan in loans:
            loan_balance = self.loans[loan]
            exposure += loan_balance

        return exposure
    
    def get_borrower(self, loan_id):
        for borrower_id, values in self.borrowers.items():
            loans = values[0]
            if loan_id in loans:
                return borrower_id
            
        return ""
    
    def get_available_credit(self, borrower_id):
        exposure = self.get_borrower_exposure(borrower_id)
        return self.borrowers[borrower_id][1] - exposure