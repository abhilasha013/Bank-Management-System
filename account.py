class BankAccount:
    def __init__(self,account_number,branch,ifsc_code):
        self.account_number = account_number
        self.branch = branch
        self.ifsc_code = ifsc_code
        self.balance = 0
        self.transaction_history = []


    def display_account_details(self):
        print(f' account_number      :  {self.account_number}')
        print(f' branch              :  {self.branch}')
        print(f' ifsc_code           :  {self.ifsc_code}')
        print(f' balance             :  {self.balance}')
        print(f' transaction_history :  {self.transaction_history}')


   
    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            self.transaction_history.append(f" Deposited :{amount}")
            print("Amount credited successfully")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance = self.balance - amount
                self.transaction_history.append(f'Debited:{amount}')
            else:
                 print("Insufficient account balance")
        else:
            print("Invalid withdrawl amount")


           
                
            
            
