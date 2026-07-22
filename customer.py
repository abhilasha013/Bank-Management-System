from account import BankAccount

class Customer:
    def __init__(self,id,name,contact_details,bank_account):
        self.id = id
        self.name = name
        self.contact_details = contact_details
        self.bank_account = bank_account

    def display_customer_details(self):
        print(f'Customer_id                  :   {self.id}')
        print(f'Customer_name                :   {self.name}')
        print(f'Customer_contact_details     :   {self.contact_details}')
        print("Bank Account Details:")
        self.bank_account.display_account_details()
        

