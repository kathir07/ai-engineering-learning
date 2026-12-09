from dataclasses import dataclass, field
from datetime import datetime

class InsufficientFundError(Exception):

    """ Raised when withdraw amount exceed than balance"""

    def __init__(self, balance: float, requested: float):
        self.balance = balance
        self.requested = requested
        self.deficit = requested - balance
        super().__init__(f"Insufficient Fund!, Balance Amount: {balance}, Requested Amount: {requested}, Short by: {self.deficit}")



class BankAccount:

    """ Initialze when the Bank account Creation"""
    def __init__(self, owner: str, initial: float = 0.0):

        if initial < 0:
            raise ValueError("Initial Balance Cannot be negative")

        self.owner =  owner
        self.balance = initial
        self.history = list[Transaction]

    """  Add the amount into the exising balance"""
    def deposit(self, amount:float) -> None:

        if amount < 0:
            raise ValueError("Deposit must be positive")

        self.balance += amount

    """ Deduct amount into the exisitng balance"""
    def withdraw(self, amount: float) -> None:

        if amount < 0:
            raise ValueError("Withdraw must be positive")

        if amount > self.balance:
            raise InsufficientFundError(self.balance, amount)

        self.balance -= amount

    @property
    def getbalance(self) -> float:
        return self.balance

    def __str__(self):
        return f"Name: {self.owner}: Balance: {round(self.balance, 2)}"

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', balance={round(self.balance, 2)})"

@dataclass(frozen=True)
class Transaction:
    kind: str
    amount: float
    timestamp: datetime = field(default_factory=datetime.now)