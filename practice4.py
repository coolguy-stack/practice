from dataclasses import dataclass, asdict
import argparse
from typing import Optional, List
import json
import os

@dataclass
class Account:
    id: int
    name: str
    balance: float = 0.0

class Bank:
    def __init__(self):
        self._accounts = {}
        self.next_id = 1

    def create_account(self, name: str, initial_balance: float = 0.0) -> Account:
        account = Account(self.next_id, name, initial_balance)
        self._accounts[self.next_id] = account
        self.next_id += 1
        return account

    def get_account(self, id: int) -> Account:
        return self._accounts.get(id, None)

    def rename_account(self, id: int, new_name: str) -> bool:
        if id in self._accounts:
            self._accounts[id].name = new_name
            return True
        return False

    def close_account(self, id: int) -> bool:
        if id in self._accounts:
            del self._accounts[id]
            return True
        return False

    def list_accounts(self) -> List[Account]:
        return list(self._accounts.values())

    def get_account_by_name(self, name: str) -> List[Account]:
        res = []
        for account in self._accounts.values():
            if account.name == name:
                res.append(account)
        return res

    def withdraw(self, id:int, amount:float) -> bool:
        if id in self._accounts and 0 < amount <= self._accounts[id].balance:
            self._accounts[id].balance -= amount
            return True
        return False

    def deposit(self, id:int, amount:float) -> bool:
        if id in self._accounts and amount >= 0:
            self._accounts[id].balance += amount
            return True
        return False

    def transfer(self, from_id:int, to_id:int, amount:float) -> bool:
        if from_id in self._accounts and to_id in self._accounts and 0 < amount <= self._accounts[from_id].balance:
            self._accounts[from_id].balance -= amount
            self._accounts[to_id].balance += amount
            return True
        return False


def save_bank(bank: Bank, path: str = "bank.json") -> None:
    data = {
        "next_id": bank.next_id,
        "accounts": [asdict(a) for a in bank.list_accounts()],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def load_bank(path: str = "bank.json") -> Bank:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        bank = Bank()
        bank.next_id = data.get("next_id", 1)
        for rec in data.get("accounts", []):
            bank._accounts[rec["id"]] = Account(**rec)
        return bank
    return Bank()

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bank", description="Bank account management")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    sp = subparsers.add_parser("create", help="Create a new account")
    sp.add_argument("-n", "--name", type=str, required=True, help="Account holder's name")
    sp.add_argument("-b", "--balance", type=float, default=0.0, help="Initial balance")
    sp.set_defaults(func=create_account)

    sp = subparsers.add_parser("list", help="List all accounts")
    sp.set_defaults(func=list_accounts)

    sp = subparsers.add_parser("get", help="Get account details by ID")
    sp.add_argument("-i", "--id", type=int, required=True, help="Account ID")
    sp.set_defaults(func=get_account)

    sp = subparsers.add_parser("rename", help="Rename an account")
    sp.add_argument("-i", "--id", type=int, required=True, help="Account ID")
    sp.add_argument("-n", "--name", type=str, required=True, help="New name")
    sp.set_defaults(func=rename_account)

    sp = subparsers.add_parser("close", help="Close an account")
    sp.add_argument("-i", "--id", type=int, required=True, help="Account ID")
    sp.set_defaults(func=close_account) 

    sp = subparsers.add_parser("deposit", help="Deposit money into an account")
    sp.add_argument("-i", "--id", type=int, required=True, help="Account ID")
    sp.add_argument("-a", "--amount", type=float, required=True, help="Amount to deposit")
    sp.set_defaults(func=deposit)

    sp = subparsers.add_parser("withdraw", help="Withdraw money from an account")
    sp.add_argument("-i", "--id", type=int, required=True, help="Account ID")
    sp.add_argument("-a", "--amount", type=float, required=True, help="Amount to withdraw")
    sp.set_defaults(func=withdraw)

    sp = subparsers.add_parser("transfer", help="Transfer money between accounts")
    sp.add_argument("-f", "--from-id", type=int, required=True, help="From Account ID")
    sp.add_argument("-t", "--to-id", type=int, required=True, help="To Account ID")
    sp.add_argument("-a", "--amount", type=float, required=True, help="Amount to transfer")
    sp.set_defaults(func=transfer)  

    return parser

def create_account(args):
    bank = load_bank()
    account = bank.create_account(args.name, args.balance)
    save_bank(bank)
    print(f"Created account: {account}")

def get_account(args):
    bank = load_bank()
    account = bank.get_account(args.id)
    if account:
        print(f"Account details: {account}")
    else:
        print(f"Account with ID {args.id} not found.")

def list_accounts(args):
    bank = load_bank()
    accounts = bank.list_accounts()
    if accounts:
       for a in accounts:
           print(f"{a}")
    else:
       print("No accounts found.")

def rename_account(args):
    bank = load_bank()
    if bank.rename_account(args.id, args.name):
        save_bank(bank)
        print(f"Renamed account {args.id} to {args.name}.")
    else:
        print(f"Account with ID {args.id} not found.")

def close_account(args):
    bank = load_bank()
    if bank.close_account(args.id):
        save_bank(bank)
        print(f"Closed account {args.id}.")
    else:
        print(f"Account with ID {args.id} not found.")

def deposit(args):
    bank = load_bank()
    if bank.deposit(args.id, args.amount):
        save_bank(bank)
        print(f"Deposited {args.amount} to account {args.id}.")
    else:
        print(f"Account with ID {args.id} not found.")

def withdraw(args):
    bank = load_bank()
    if bank.withdraw(args.id, args.amount):
        save_bank(bank)
        print(f"Withdrew {args.amount} from account {args.id}.")
    else:
        print(f"Account with ID {args.id} not found or insufficient funds.")

def transfer(args):
    bank = load_bank()
    if bank.transfer(args.from_id, args.to_id, args.amount):
        save_bank(bank)
        print(f"Transferred {args.amount} from account {args.from_id} to account {args.to_id}.")
    else:
        print(f"Transfer failed. Check account IDs and balances.")



def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    raise SystemExit(main())



