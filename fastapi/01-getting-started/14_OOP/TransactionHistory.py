class TransactionHistory:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": amount
        }

        self.transactions.append(transaction)

    def show_transactions(self):
        for transaction in self.transactions:
            print(
                f"{transaction['type']}: "
                f"${transaction['amount']:.2f}"
            )