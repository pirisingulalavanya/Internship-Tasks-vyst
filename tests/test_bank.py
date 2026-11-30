import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bank import Bank
from exceptions import (AccountNotFoundError, AuthenticationError, BankError,
                        InsufficientFundsError, InvalidAmountError, StorageError)
from storage import JSONStorage


class BankTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "accounts.json")
        self.bank = Bank(JSONStorage(self.path))
        self.acc = self.bank.create_account("Asha", "1234", 500)

    def tearDown(self):
        self.tmp.cleanup()

    def test_create_account(self):
        self.assertEqual(self.acc.acc_no, 1001)
        self.assertEqual(self.acc.balance, 500)

    def test_pin_is_hashed(self):
        self.assertNotEqual(self.acc.pin_hash, "1234")

    def test_bad_pin_format_rejected(self):
        with self.assertRaises(BankError):
            self.bank.create_account("Ravi", "12", 0)

    def test_deposit_and_withdraw(self):
        self.bank.deposit(1001, 250)
        self.bank.withdraw(1001, "1234", 100)
        self.assertEqual(self.bank.check_balance(1001, "1234"), 650)

    def test_insufficient_funds(self):
        with self.assertRaises(InsufficientFundsError):
            self.bank.withdraw(1001, "1234", 9999)

    def test_invalid_amount(self):
        with self.assertRaises(InvalidAmountError):
            self.bank.deposit(1001, -5)

    def test_wrong_pin(self):
        with self.assertRaises(AuthenticationError):
            self.bank.check_balance(1001, "0000")

    def test_account_not_found(self):
        with self.assertRaises(AccountNotFoundError):
            self.bank.deposit(9999, 10)

    def test_transaction_history(self):
        self.bank.deposit(1001, 100)
        self.bank.withdraw(1001, "1234", 50)
        history = self.bank.transaction_history(1001, "1234")
        self.assertEqual([t["type"] for t in history],
                         ["DEPOSIT", "DEPOSIT", "WITHDRAW"])
        self.assertEqual(len(self.bank.transaction_history(1001, "1234", 2)), 2)

    def test_transfer(self):
        other = self.bank.create_account("Ravi", "4321", 0)
        self.bank.transfer(1001, "1234", other.acc_no, 200)
        self.assertEqual(self.bank.check_balance(1001, "1234"), 300)
        self.assertEqual(self.bank.check_balance(other.acc_no, "4321"), 200)

    def test_list_accounts(self):
        rows = self.bank.list_accounts()
        self.assertEqual(rows[0]["name"], "Asha")
        self.assertNotIn("pin_hash", rows[0])

    def test_persistence(self):
        reloaded = Bank(JSONStorage(self.path))
        self.assertEqual(reloaded.get_account(1001).name, "Asha")
        self.assertEqual(reloaded.next_acc_no, 1002)

    def test_corrupted_file(self):
        with open(self.path, "w") as f:
            f.write("{not valid json")
        with self.assertRaises(StorageError):
            Bank(JSONStorage(self.path))


if __name__ == "__main__":
    unittest.main()