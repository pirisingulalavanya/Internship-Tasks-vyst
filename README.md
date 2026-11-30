# Bank Management System (Enhanced)

A command-line banking application in Python with a modular design, JSON data persistence, custom exception handling and unit tests.

## Requirements covered
| Requirement | Where it is implemented |
| --- | --- |
| Git repository and README | This repo, with small commits per feature |
| Separate Python modules | `exceptions.py`, `models.py`, `storage.py`, `bank.py`, `main.py` |
| JSON-based data persistence | `storage.py` saves to `data/accounts.json` (safe write via temp file) |
| Exception handling | Custom errors in `exceptions.py`, handled in `main.py` so the app never crashes |
| Transaction history | Every action is logged; view all or the last N transactions |
| Balance enquiry | PIN-protected balance check |
| Deposit and withdrawal | Validates amounts, blocks overdrafts |
| Account creation | Auto-generated account number, 4-digit PIN stored as a SHA-256 hash |

Bonus: money transfer between accounts and account deletion.

## Project structure
```
bank-management-system/
├── main.py            # CLI menu (user interaction only)
├── app.py             # Streamlit web interface
├── bank.py            # Business logic (create, deposit, withdraw, ...)
├── models.py          # Account class + transaction logging
├── storage.py         # JSON load/save
├── exceptions.py      # Custom exceptions
├── requirements.txt   # streamlit
├── tests/test_bank.py # 12 unit tests
├── .gitignore
└── README.md
```

## How to run
```bash
git clone https://github.com/pirisingulalavanya/Bank-Management-System.git
cd bank-management-system
python main.py
```

## Run the web interface (Streamlit)
```bash
pip install -r requirements.txt
streamlit run app.py
```
Opens in the browser with pages for the dashboard, account creation, deposit, withdrawal, balance enquiry, transaction history (with chart and CSV download) and transfer. It uses the same logic and data file as the command-line version.

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Design notes
- **Separation of concerns:** the menu, business logic, data model and storage are independent modules, so storage could be swapped for a database without touching the logic.
- **Security:** PINs are hashed, and data files are excluded from Git.
- **Reliability:** a corrupted data file gives a clear error message, and saving writes to a temp file first so data isn't lost mid-write.

## Future improvements
- Use `Decimal` instead of `float` for money
- Add salted PIN hashing (e.g. bcrypt) and account lockout after failed attempts
- Replace JSON with SQLite, then expose a REST API with FastAPI