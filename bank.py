#Bank business logic: create account, deposit, withdraw, balance, history
from exceptions import (AccountNotFoundError, AuthenticationError, BankError)
from models import Account, hash_pin
from storage import JSONStorage


class Bank:
    def __init__(self, storage=None):
        self.storage = storage or JSONStorage()
        self.accounts = {}
        self.next_acc_no = 1001
        self._load()

    def _load(self):
        records = self.storage.load()
        self.accounts = {r["acc_no"]: Account.from_dict(r) for r in records}
        if self.accounts:
            self.next_acc_no = max(self.accounts) + 1

    def _save(self):
        self.storage.save([a.to_dict() for a in self.accounts.values()])

    # ---------- lookup / security ----------
    def get_account(self, acc_no):
        if acc_no not in self.accounts:
            raise AccountNotFoundError(f"Account {acc_no} not found.")
        return self.accounts[acc_no]

    def authenticate(self, acc_no, pin):
        account = self.get_account(acc_no)
        if not account.verify_pin(pin):
            raise AuthenticationError("Incorrect PIN.")
        return account

    # ---------- required features ----------
    def create_account(self, name, pin, initial_deposit=0.0):
        if not name.strip():
            raise BankError("Name cannot be empty.")
        if not (pin.isdigit() and len(pin) == 4):
            raise BankError("PIN must be exactly 4 digits.")
        if initial_deposit < 0:
            raise BankError("Initial deposit cannot be negative.")
        account = Account(self.next_acc_no, name.strip(), hash_pin(pin))
        if initial_deposit > 0:
            account.deposit(initial_deposit)
        self.accounts[account.acc_no] = account
        self.next_acc_no += 1
        self._save()
        return account

    def deposit(self, acc_no, amount):
        account = self.get_account(acc_no)
        account.deposit(amount)
        self._save()
        return account

    def withdraw(self, acc_no, pin, amount):
        account = self.authenticate(acc_no, pin)
        account.withdraw(amount)
        self._save()
        return account

    def check_balance(self, acc_no, pin):
        return self.authenticate(acc_no, pin).balance

    def transaction_history(self, acc_no, pin, last_n=None):
        return self.authenticate(acc_no, pin).get_history(last_n)

    def list_accounts(self):
        """Summary of every account (never includes PIN data)."""
        return [{"acc_no": a.acc_no, "name": a.name, "balance": a.balance,
                 "transactions": len(a.transactions)}
                for a in self.accounts.values()]

    # ---------- bonus features ----------
    def transfer(self, from_no, pin, to_no, amount):
        sender = self.authenticate(from_no, pin)
        receiver = self.get_account(to_no)
        if from_no == to_no:
            raise BankError("Cannot transfer to the same account.")
        sender.withdraw(amount, kind="TRANSFER_OUT")
        receiver.deposit(amount, kind="TRANSFER_IN")
        self._save()

    def delete_account(self, acc_no, pin):
        self.authenticate(acc_no, pin)
        del self.accounts[acc_no]
        self._save()