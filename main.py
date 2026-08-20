from dataclasses import dataclass, field
from datetime import datetime
from sortedcontainers import SortedDict


@dataclass(frozen=True)
class Transaction:
    timestamp: datetime
    type: str
    amount: float
    description: str


@dataclass
class Account:
    id: int
    customer_name: str
    balance: float
    transactions: SortedDict = field(default_factory=SortedDict)

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount


class BankLedger:
    def __init__(self):
        self.accounts = SortedDict()

    def add_account(self, id, name, balance):
        self.accounts[id] = Account(id, name, balance)

    def add_money(self, id, amount, time, description):
        acc = self.accounts[id]
        acc.deposit(amount)
        acc.transactions[time] = Transaction(
            time, "CREDIT", amount, description
        )

    def debit_money(self, id, amount, time, description):
        acc = self.accounts[id]
        if acc.balance >= amount:
            acc.withdraw(amount)
            acc.transactions[time] = Transaction(
                time, "DEBIT", amount, description
            )
            return True
        print("[ERROR] Insufficient funds")
        return False

    def get_statement(self, id, start, end):
        acc = self.accounts[id]
        keys = acc.transactions.irange(
            start, end, inclusive=(True, True)
        )
        return [acc.transactions[k] for k in keys]


def main():
    ledger = BankLedger()

    while True:
        print("\nSECUREBANK - CONSOLE MENU")
        print("1. Add Account")
        print("2. Add Money (Deposit)")
        print("3. Debit Money (Withdrawal)")
        print("4. Display User Statement")
        print("5. Exit")

        choice = input("Select Option: ")

        if choice == "1":
            id = int(input("Enter Account ID: "))
            name = input("Enter Customer Name: ")
            balance = float(input("Enter Initial Balance: "))

            ledger.add_account(id, name, balance)
            print(f"[SUCCESS] Account {id} created for {name} | "
                  f"Balance: ₹{balance:,.2f}")

        elif choice == "2":
            id = int(input("Enter Account ID: "))
            amount = float(input("Enter Amount: "))
            time = datetime.fromisoformat(
                input("Enter Date-Time (YYYY-MM-DDTHH:MM:SS): ")
            )
            desc = input("Enter Description: ")

            ledger.add_money(id, amount, time, desc)
            print(f"[SUCCESS] Account {id} credited with +₹{amount:,.2f} | "
                  f"New Balance: ₹{ledger.accounts[id].balance:,.2f}")

        elif choice == "3":
            id = int(input("Enter Account ID: "))
            amount = float(input("Enter Amount: "))
            time = datetime.fromisoformat(
                input("Enter Date-Time (YYYY-MM-DDTHH:MM:SS): ")
            )
            desc = input("Enter Description: ")

            if ledger.debit_money(id, amount, time, desc):
                print(f"[SUCCESS] Account {id} debited with -₹{amount:,.2f} | "
                      f"New Balance: ₹{ledger.accounts[id].balance:,.2f}")

        elif choice == "4":
            id = int(input("Enter Account ID: "))
            start = datetime.fromisoformat(input("Enter Start Date-Time: "))
            end = datetime.fromisoformat(input("Enter End Date-Time: "))

            acc = ledger.accounts[id]
            txs = ledger.get_statement(id, start, end)

            print(f"\nACCOUNT STATEMENT: {id} ({acc.customer_name})")
            print(f"Filter Period: {start.date()} to {end.date()}")
            print("\nDATE & TIME | TYPE | AMOUNT | DESCRIPTION")

            for tx in txs:
                sign = "+" if tx.type == "CREDIT" else "-"
                print(f"{tx.timestamp.isoformat()} | {tx.type} | "
                      f"{sign}₹{tx.amount:,.2f} | {tx.description}")

            print(f"\nStatement complete ({len(txs)} transaction(s) "
                  f"found in date range)")

        elif choice == "5":
            print("Exiting SecureBank. Goodbye!")
            break

        else:
            print("[ERROR] Invalid option")


if __name__ == "__main__":
    main()