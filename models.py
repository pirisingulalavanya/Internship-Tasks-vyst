#Account model: holds balance and transaction history.
import hashlib
from datetime import datetime

from exceptions import InsufficientFundsError, InvalidAmountError


def hash_pin(pin: str) -> str:
    """Return a SHA-256 hash so the PIN is never stored in plain text."""
    return hashlib.sha256(pin.encode()).hexdigest()


class Account:
    def __init__(self, acc_no, name, pin_hash, balance=0.0, transactions=None):
        self.acc_no = acc_no
        self.name = name
        self.pin_hash = pin_hash
        self.balance = round(balance, 2)
        self.transactions = transactions if transactions is not None else []

    # ---------- validation / logging ----------
    @staticmethod
    def _validate_amount(amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

    def _log(self, kind, amount):
        self.transactions.append({
            "id": len(self.transactions) + 1,
            "type": kind,
            "amount": amount,
            "balance_after": self.balance,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

    # ---------- operations ----------
    def deposit(self, amount, kind="DEPOSIT"):
        self._validate_amount(amount)
        self.balance = round(self.balance + amount, 2)
        self._log(kind, amount)

    def withdraw(self, amount, kind="WITHDRAW"):
        self._validate_amount(amount)
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds. Available balance: {self.balance:.2f}")
        self.balance = round(self.balance - amount, 2)
        self._log(kind, amount)

    def verify_pin(self, pin):
        return self.pin_hash == hash_pin(pin)

    def get_history(self, last_n=None):
        """Return all transactions, or only the most recent `last_n`."""
        return self.transactions if last_n is None else self.transactions[-last_n:]

    # ---------- (de)serialisation ----------
    def to_dict(self):
        return {"acc_no": self.acc_no, "name": self.name,
                "pin_hash": self.pin_hash, "balance": self.balance,
                "transactions": self.transactions}

    @classmethod
    def from_dict(cls, data):
        return cls(data["acc_no"], data["name"], data["pin_hash"],
                   data["balance"], data["transactions"])