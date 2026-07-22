from bank import *
from customer import *
from account import *

class Bank:
    def __init__(self,bank_name):
        self.bank_name = bank_name
        self.customers = []
      
        

    def add_customer(self,customer):
        self.customers.append(customer)
        print(f'{customer.name}added successfully')
    
    def show_customers(self):
        print(f"\nBank Name: {self.bank_name}")
        print("-" * 50)

        for customer in self.customers:
            customer.display_customer_details()
            print("-" * 50)


    def find_customer(self,customer_id):
        for customer in self.customers:
            if customer.id == customer_id:
                return  customer
        return None
    
    def deposit_money(self,customer_id, amount):
        customer = self.find_customer(customer_id)
        if customer:
            customer.bank_account.deposit(amount)
        else:
             print("Customer not found")


    def withdraw_money(self,customer_id, amount):
        customer = self.find_customer(customer_id)
        if customer:
            customer.bank_account.withdraw(amount)
        else:
             print("Customer not found")


bank = Bank("State Bank of India")
account1 = BankAccount("1001", "Mumbai", "SBIN0001")
account2 = BankAccount("1002", "Delhi", "SBIN0002")

customer1 = Customer(101, "Abhilasha", "9876543210", account1)
customer2 = Customer(102, "Rahul", "9876501234", account2)

bank.add_customer(customer1)
bank.add_customer(customer2)

bank.withdraw_money(101, 1500)
bank.withdraw_money(102, 3000)

bank.show_customers()