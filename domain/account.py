from abc import ABC, abstractmethod
from domain.bank import Bank

class IAccount(ABC):

    #NOTE: compositions use interfaces with no concrete implementations
    # def __init__(self, account_number: str, holder: Bank):

    #     self._account_number: str = account_number.strip().lower()
    #     self._holder: Bank = holder
    #     self._balance: float = 0

    @abstractmethod
    def deposit(self, amount: float) -> None: pass

    @abstractmethod
    def withdraw(self, amount: float) -> None: pass

    @abstractmethod
    def transfer(self, amount: float, target_account: IAccount) -> None: pass

    @abstractmethod
    def get_account_number(self) -> str: pass
    
    @abstractmethod
    def get_holder(self) -> Bank: pass
    
    @abstractmethod
    def get_balance(self) -> float: pass