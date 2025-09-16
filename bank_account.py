import random
from enum import Enum

class BankType(Enum):
    commercial = "Commercial"
    microfinance = "Microfinance"


class AccountType(Enum):
    savings = "Savings"
    current = "Current"

class TransactionType(Enum):
    credit = "Credit"
    debit = "Debit"


class Bank:
    total_banks = 0

    def __init__(self, bank_name, bank_type: BankType, bank_branches=None):
        if bank_branches is None:
            bank_branches = []

        self.bank_name = bank_name
        self.bank_type = bank_type
        self.bank_branches = bank_branches
        self._bank_total_customers = 0
        self._bank_all_accounts = []
        self._bank_all_tansactions = []
        Bank.total_banks += 1
	import random
from enum import Enum

class BankType(Enum):
    commercial = "Commercial"
    microfinance = "Microfinance"


class AccountType(Enum):
    savings = "Savings"
    current = "Current"

class TransactionType(Enum):
    credit = "Credit"
    debit = "Debit"


class Bank:
    total_banks = 0

    def __init__(self, bank_name, bank_type: BankType, bank_branches=None):
        if bank_branches is None:
            bank_branches = []

        self.bank_name = bank_name
        self.bank_type = bank_type
        self.bank_branches = bank_branches
        self.bank_total_customers = 0
        self.bank_all_accounts = []
        self.bank_all_tansactions = []

        Bank.total_banks += 1


class Account(Bank):
    def __init__(self, bank: Bank, acct_name, acct_type: AccountType, acct_balance=0, bank_branches="Main"):
        self.bank = bank
        self.acct_name = acct_name
        self.acct_type = acct_type
        self.acct_balance = acct_balance
        self.acct_number = random.randint(1000000000, 9999999999)
        self.transaction_count = 0
        self.transactions = []

        bank.bank_all_accounts.append(self)
        bank.bank_total_customers +=1

    def deposit(self, amount):
        self.acct_balance += amount
        self.transactions.append((TransactionType.credit, amount))

        print(f"{amount} deposited to {self.acct_name}'s account. New account balance is: {self.acct_balance}")


    def withdraw(self, amount):
        if amount > self.acct_balance:
            print("Insufficient funds !!!")
        else:
            self.acct_balance -= amount
        self.transactions.append((TransactionType.debit, amount))
        self.bank.bank_all_tansactions.append((self.acct_number, TransactionType.debit, amount))
        print(f"{amount} has been withdrawn from {self.acct_name}'s account. New account balance is: {self.acct_balance}")

firstbank = Bank("FirstBank", BankType.commercial, ["Jos", "Bauchi", "Lagos", "Kano", "Abuja"])
Gtbank = Bank("GTBank", BankType.commercial, ["Abia", "Borno", "Keffi", "Kaduna"])
opay = Bank("Opay", BankType.microfinance, ["Bukuru", "Benin", "Lagos", "Kano", "Abuja"])
firstbank = Bank("FirstBank", BankType.commercial, ["Benue", "Lafia", "Kano", "Abuja", "Jos"])
kudabank = Bank("KudaBank", BankType.microfinance, ["Jos", "Bauchi", "Lagos", "Abuja"])

Jerry = Account(Gtbank, "Jerry", AccountType.savings, 8000, "Jos")
Henry = Account(firstbank, "Henry", AccountType.current, 2000, "Bauchi")
Mary = Account(opay, "Mary", AccountType.savings, 5000, "Kano")
Harry = Account(Gtbank, "Harry", AccountType.current, 6500 )
Julls = Account(kudabank, "Julls", AccountType.savings, 9000, "Benin")

print(Jerry.__dict__)
print(Henry.__dict__)
print(Mary.__dict__)
print(Harry.__dict__)
print(Julls.__dict__)




class Account(Bank):
    def __init__(self, bank: Bank, acct_name, acct_type: AccountType, acct_balance=0, bank_branches="Main"):
        self.bank = bank
        self.acct_name = acct_name
        self.acct_type = acct_type
        self.acct_balance = acct_balance
        self.acct_number = random.randint(1000000000, 9999999999)
        self.transaction_count = 0
        self.transactions = []

        bank.bank_all_accounts.append(self)
        bank.bank_total_customers +=1

    def deposit(self, amount):
        self.acct_balance += amount
        self.transactions.append((TransactionType.credit, amount))

        print(f"{amount} deposited to {self.acct_name}'s account. New account balance is: {self.acct_balance}")


    def withdraw(self, amount):
        if amount > self.acct_balance:
            print("Insufficient funds !!!")
        else:
            self.acct_balance -= amount
        self.transactions.append((TransactionType.debit, amount))
        self.bank.bank_all_tansactions.append((self.acct_number, TransactionType.debit, amount))
        print(f"{amount} has been withdrawn from {self.acct_name}'s account. New account balance is: {self.acct_balance}")

firstbank = Bank("FirstBank", BankType.commercial, ["Jos", "Bauchi", "Lagos", "Kano", "Abuja"])
Gtbank = Bank("GTBank", BankType.commercial, ["Abia", "Borno", "Keffi", "Kaduna"])
opay = Bank("Opay", BankType.microfinance, ["Bukuru", "Benin", "Lagos", "Kano", "Abuja"])
firstbank = Bank("FirstBank", BankType.commercial, ["Benue", "Lafia", "Kano", "Abuja", "Jos"])
kudabank = Bank("KudaBank", BankType.microfinance, ["Jos", "Bauchi", "Lagos", "Abuja"])

Jerry = Account(Gtbank, "Jerry", AccountType.savings, 8000, "Jos")
Henry = Account(firstbank, "Henry", AccountType.current, 2000, "Bauchi")
Mary = Account(opay, "Mary", AccountType.savings, 5000, "Kano")
Harry = Account(Gtbank, "Harry", AccountType.current, 6500 )
Julls = Account(kudabank, "Julls", AccountType.savings, 9000, "Benin")

print(Jerry.__dict__)
print()
print(Henry.__dict__)
print()
print(Mary.__dict__)
print()
print(Harry.__dict__)
print()
print(Julls.__dict__)


