from domain.account import IAccount
from domain.bank import Bank

class CheckingAccount(IAccount):

    def __init__(self, account_number: str, bank: Bank, overdraft_limit: float):

        self._account_number: str = account_number.strip().lower()
        self._holder: Bank = bank
        self._balance: float = 0
        self._overdraft_limit: float = overdraft_limit

    def deposit(self, amount: float) -> None:
        
        if amount <= 0: raise Exception("Deposit amount must be positive")

        self._balance += amount

    def withdraw(self, amount: float) -> None:

        if amount <= 0: raise Exception("Withdrawal amount must be positive")

        if amount > self._balance + self._overdraft_limit: raise Exception("Withdrawal amount exceeds overdraft limit")

        self._balance -= amount

    def get_account_number(self) -> str: return self._account_number.capitalize()
    
    def get_holder(self) -> Bank: return self._holder
    
    def get_balance(self) -> float: return self._balance

    def get_overdraft_limit(self) -> float: return self._overdraft_limit
    
    def set_overdraft_limit(self, limit: float) -> None:
        
        if limit <= 0: raise Exception("Overdraft limit must be positive")

        self._overdraft_limit = limit