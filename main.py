from bank import Bank
from exceptions import BankError

MENU = """
========== BANK MANAGEMENT SYSTEM ==========
1. Create account
2. Deposit
3. Withdraw
4. Balance enquiry
5. Transaction history
6. Transfer money
7. Delete account
0. Exit
============================================"""


def read_int(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        raise BankError("Please enter a valid number.")


def read_amount(prompt):
    try:
        return float(input(prompt).strip())
    except ValueError:
        raise BankError("Please enter a valid amount.")


def print_history(transactions):
    if not transactions:
        print("No transactions yet.")
        return
    print(f"{'#':<4}{'Date & Time':<21}{'Type':<14}{'Amount':>10}{'Balance':>12}")
    print("-" * 61)
    for t in transactions:
        print(f"{t['id']:<4}{t['time']:<21}{t['type']:<14}"
              f"{t['amount']:>10.2f}{t['balance_after']:>12.2f}")


def handle(choice, bank):
    if choice == "1":
        name = input("Full name: ")
        pin = input("Set a 4-digit PIN: ")
        initial = read_amount("Initial deposit (0 for none): ")
        acc = bank.create_account(name, pin, initial)
        print(f"Account created! Your account number is {acc.acc_no}")
    elif choice == "2":
        acc = bank.deposit(read_int("Account number: "), read_amount("Amount: "))
        print(f"Deposited. New balance: {acc.balance:.2f}")
    elif choice == "3":
        acc = bank.withdraw(read_int("Account number: "), input("PIN: "),
                            read_amount("Amount: "))
        print(f"Withdrawn. New balance: {acc.balance:.2f}")
    elif choice == "4":
        acc_no = read_int("Account number: ")
        balance = bank.check_balance(acc_no, input("PIN: "))
        print(f"Current balance: {balance:.2f}")
    elif choice == "5":
        acc_no = read_int("Account number: ")
        pin = input("PIN: ")
        count = input("How many recent transactions? (press Enter for all): ").strip()
        last_n = int(count) if count.isdigit() and int(count) > 0 else None
        print_history(bank.transaction_history(acc_no, pin, last_n))
    elif choice == "6":
        bank.transfer(read_int("Your account number: "), input("PIN: "),
                      read_int("Receiver account number: "), read_amount("Amount: "))
        print("Transfer successful.")
    elif choice == "7":
        bank.delete_account(read_int("Account number: "), input("PIN: "))
        print("Account deleted.")
    else:
        print("Invalid choice. Try again.")


def main():
    try:
        bank = Bank()
    except BankError as e:
        print(f"Startup error: {e}")
        return
    while True:
        print(MENU)
# This reads which option the user picked. It's then passed to handle(choice, bank), which runs the matching block below.        
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Thank you for banking with us. Goodbye!")
            break
        try:
            handle(choice, bank)
        except BankError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()