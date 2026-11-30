#Custom exceptions for the Bank Management System.


class BankError(Exception):
    """Base class for all bank-related errors."""
class InvalidAmountError(BankError):
    """Amount is zero, negative or not a number."""
class InsufficientFundsError(BankError):
    """Withdrawal or transfer is larger than the balance."""
class AccountNotFoundError(BankError):
    """No account exists with the given number."""
class AuthenticationError(BankError):
    """PIN does not match."""
class StorageError(BankError):
    """Data file could not be read or written."""