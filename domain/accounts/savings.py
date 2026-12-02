from domain.account import Account
from domain.bank import Bank


class SavingsAccount(Account):

    def __init__(self, account_number: str, bank: Bank, interest_rate: float):

        super().__init__(account_number, bank)
        self._interest_rate: float = interest_rate

    def deposit(self, amount: float) -> None:
        
        if amount <= 0: raise Exception("Deposit amount must be positive")

        self._balance += amount

    def withdraw(self, amount: float) -> None:

        if amount <= 0: raise Exception("Withdrawal amount must be positive")

        if amount > self._balance: raise Exception("Withdrawal amount exceeds balance")

        self._balance -= amount

    def apply_monthly_interest(self) -> None:

        self._balance += self._balance * self._interest_rate

    def get_interest_rate(self) -> float:

        return self._interest_rate
    
    def set_interest_rate(self, rate: float) -> None:

        if rate <= 0 or rate >= 1: raise Exception("Interest rate must be between 0 and 1")

        self._interest_rate = rate