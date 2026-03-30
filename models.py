class Transaction:
    def __init__(self, amount, description, date, category_id):
        self.amount = amount
        self.description = description
        self.date = date
        self.category_id = category_id

    def __str__(self):
        return f"{self.description}: {self.amount} руб., {self.date}"


class Category:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __str__(self):
        return f"{self.id}. {self.name}"


class FinanceManager:
    def __init__(self):
        self.transactions = []
        self.categories = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def get_balance(self):
        total = 0
        for transaction in self.transactions:
            total += transaction.amount
        return total

    def get_transactions_by_category(self, category_id):
        transactions = []
        for transaction in self.transactions:
            if transaction.category_id == category_id:
                transactions.append(transaction)
        return transactions