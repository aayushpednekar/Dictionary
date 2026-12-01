class Bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal

    def deposit(self,amount):
        self.bal += amount
        print(f"Deposited: {amount}. New balance: {self.bal}")

    def withdraw(self,amount):
        print