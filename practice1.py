class Accounts:
    def __init__(self, id, name, balance=0):
        self.id = id
        self.name = name
        self.balance = balance

class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_id = 1


    def create_account(self, name, initial_balance=0):
        account = Accounts(self.next_id, name, initial_balance)
        self.accounts[self.next_id] = account
        self.next_id += 1
        return account

    def get_account(self, id):
        return self.accounts.get(id, None)

    def rename_account(self, id, new_name):
        if id in self.accounts:
            self.accounts[id].name = new_name
            return True
        return False

    def close_account(self, id):
        if id in self.accounts:
            del self.accounts[id]
            return True
        return False


    def deposit(self, id, amount):
        if id in self.accounts and amount > 0:
            self.accounts[id].balance += amount
            return True
        return False

    def withdraw(self, id, amount):
        if id in self.accounts and 0 < amount <= self.accounts[id].balance:
            self.accounts[id].balance -= amount
            return True
        return False

    def transfer(self, from_id, to_id, amount):
        if (from_id in self.accounts and to_id in self.accounts and
                0 < amount <= self.accounts[from_id].balance):
            self.accounts[from_id].balance -= amount
            self.accounts[to_id].balance += amount
            return True
        return False

if __name__ == "__main__":
    bank = Bank()
    a1 = bank.create_account("Alice", 100)
    a2 = bank.create_account("Bob", 50)
    print(a1.id, a1.name, a1.balance)  # expect: 1 Alice 100
    print(a2.id, a2.name, a2.balance)  # expect: 2 Bob 50

    bank.deposit(1, 20)
    print(bank.get_account(1).balance)  # expect: 120

    bank.transfer(1, 2, 50)
    print(bank.get_account(1).balance)  # expect: 70
    print(bank.get_account(2).balance)  # expect: 100

    # Test rename_account
    print("\n--- Testing rename_account ---")
    print(f"Before rename: {bank.get_account(1).name}")  # expect: Alice
    success = bank.rename_account(1, "Alice Cooper")
    print(f"Rename successful: {success}")  # expect: True
    print(f"After rename: {bank.get_account(1).name}")  # expect: Alice Cooper
    
    # Test renaming non-existent account
    success = bank.rename_account(999, "Non-existent")
    print(f"Rename non-existent account: {success}")  # expect: False

    # Test close_account (delete)
    print("\n--- Testing close_account (delete) ---")
    print(f"Accounts before delete: {list(bank.accounts.keys())}")  # expect: [1, 2]
    success = bank.close_account(2)
    print(f"Delete successful: {success}")  # expect: True
    print(f"Accounts after delete: {list(bank.accounts.keys())}")  # expect: [1]
    
    # Try to get deleted account
    deleted_account = bank.get_account(2)
    print(f"Getting deleted account: {deleted_account}")  # expect: None
    
    # Test deleting non-existent account
    success = bank.close_account(999)
    print(f"Delete non-existent account: {success}")  # expect: False


