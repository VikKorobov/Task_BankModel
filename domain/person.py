from domain.account import IAccount

class Person:

    def __init__(self, name: str, address: str):
        
        self._name: str = name.strip().lower()
        self._address: str = address.strip().lower()
        self._accounts: list[IAccount] = []

    def add_account(self, account: IAccount) -> None:

        if account not in self._accounts: self._accounts.append(account)

    def remove_account(self, account: IAccount) -> None:

        if account in self._accounts: self._accounts.remove(account)

    def get_name(self) -> str:

        return self._name.capitalize()
    
    def get_address(self) -> str:

        return self._address.capitalize()
    
    def get_accounts(self) -> list[IAccount]:

        return self._accounts
    
    def set_address(self, address: str) -> None:

        address = address.strip()

        if len(address) < 1: raise Exception("Address must be at least 1 character long")

        self._address = address.lower()