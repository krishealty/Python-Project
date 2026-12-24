# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 3
# Question Number: 3.1

import math
class BankAccount:
    total_accounts=0
    interest_rate=4.0
    def __init__(self,number):
        if not self.validate(number): raise ValueError("Use a six-digit account number")
        self._account_number=number
        self.__balance=0.0
        self.history=[]
        BankAccount.total_accounts+=1
    @staticmethod
    def validate(number): return len(number)==6 and number.isdigit()
    @classmethod
    def update_interest_rate(cls,rate):
        if not math.isfinite(rate) or rate<0: raise ValueError("Invalid rate")
        cls.interest_rate=rate
    def deposit(self,amount):
        if not math.isfinite(amount) or amount<=0: raise ValueError("Invalid amount")
        self.__balance+=amount; self.history.append(("Deposit",amount))
    def withdraw(self,amount):
        if not math.isfinite(amount) or not 0<amount<=self.__balance: raise ValueError("Invalid amount or insufficient funds")
        self.__balance-=amount; self.history.append(("Withdrawal",amount))
    def transfer(self,other,amount):
        if other is self: raise ValueError("Same account")
        self.withdraw(amount); other.deposit(amount)
        self.history.append(("Transfer to "+other._account_number,amount))
    def show(self): print(self._account_number,self.__balance,self.history)
accounts={}
while True:
    c=input("1 Create 2 Deposit 3 Withdraw 4 Transfer 5 View 6 Rate 0 Exit: ")
    if c=="0": break
    try:
        if c=="6": BankAccount.update_interest_rate(float(input("Rate: "))); continue
        if c not in ("1","2","3","4","5"): continue
        number=input("Account: ")
        if c=="1":
            if number in accounts: raise ValueError("Duplicate account")
            accounts[number]=BankAccount(number)
        else:
            a=accounts[number]
            if c=="2": a.deposit(float(input("Amount: ")))
            elif c=="3": a.withdraw(float(input("Amount: ")))
            elif c=="4": a.transfer(accounts[input("Recipient: ")],float(input("Amount: ")))
            else: a.show()
        print("Accounts:",BankAccount.total_accounts,"Interest:",BankAccount.interest_rate)
    except (ValueError,KeyError) as e: print("Error:",e)
