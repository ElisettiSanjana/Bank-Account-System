from abc import ABC, abstractmethod

class BankAccount(ABC):
    """Abstract class demonstrating abstraction for account types."""

    def __init__(self, account_number: str, holder_name: str, balance: float = 0.0):
        self._account_number = account_number
        self._holder_name = holder_name
        self._balance = max(0.0, balance)  # encapsulation with validation

    @property
    def account_number(self):
        return self._account_number

    @property
    def holder_name(self):
        return self._holder_name

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self._balance += amount
        return True

    @abstractmethod
    def withdraw(self, amount: float) -> bool:
        pass

    def display_info(self):
        return f"Account: {self._account_number} | Holder: {self._holder_name} | Balance: ₹{self._balance:.2f}"


class SavingsAccount(BankAccount):
    """Savings account with minimum balance restriction."""

    MIN_BALANCE = 500

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            return False
        if self._balance - amount < self.MIN_BALANCE:
            return False
        self._balance -= amount
        return True


class CurrentAccount(BankAccount):
    """Current account allows overdraft up to a limit."""

    OVERDRAFT_LIMIT = 10000

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            return False
        if self._balance - amount < -self.OVERDRAFT_LIMIT:
            return False
        self._balance -= amount
        return True


class Bank:
    """Bank system to manage multiple account types."""

    def __init__(self):
        self._accounts = {}

    def add_account(self, account: BankAccount):
        self._accounts[account.account_number] = account

    def get_account(self, acc_no: str):
        return self._accounts.get(acc_no)

    def deposit(self, acc_no: str, amount: float) -> str:
        account = self.get_account(acc_no)
        if not account:
            return "Account not found."
        if not account.deposit(amount):
            return "Invalid deposit amount."
        return f"Deposit successful. New balance: ₹{account.balance:.2f}"

    def withdraw(self, acc_no: str, amount: float) -> str:
        account = self.get_account(acc_no)
        if not account:
            return "Account not found."
        if not account.withdraw(amount):
            return "Withdrawal failed due to limit or invalid amount."
        return f"Withdrawal successful. New balance: ₹{account.balance:.2f}"

    def check_balance(self, acc_no: str) -> str:
        account = self.get_account(acc_no)
        if not account:
            return "Account not found."
        return f"Balance for {acc_no}: ₹{account.balance:.2f}"


# ---------------- Demo ----------------
if __name__ == "__main__":
    bank = Bank()

    # sample accounts
    bank.add_account(SavingsAccount("SA001", "Venkatesh", 2000))
    bank.add_account(CurrentAccount("CA001", "Ravi Kumar", 5000))

    print(bank.deposit("SA001", 1000))
    print(bank.withdraw("SA001", 1800))
    print(bank.withdraw("SA001", 700))  # should fail due to MIN_BALANCE

    print(bank.deposit("CA001", 2000))
    print(bank.withdraw("CA001", 15000))  # overdraft allowed up to limit

    print(bank.check_balance("CA001"))
