import uuid
from person import Person
from datetime import datetime
class Wallet:
    '''
        constructor for create wallet take:
            balance: float default is 0
    '''
    def __init__(self,balance:float=None):
        self.__id = uuid.uuid4()
        self.__balance = balance or 0
    def get_balance(self):
        return self.__balance
    def deposit(self,amount:float):
        '''
        Deposit amount to wallet        
            param amount: amount to deposit
        '''
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        self.__balance += amount
    def withdraw(self,amount:float):
        '''
        Withdraw amount from wallet        
            param amount: amount to withdraw
        '''
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        if amount > self.__balance:
            raise ValueError("insufficient balance")
        self.__balance -= amount
    def transfer_to(self,wallet:Wallet,amount:float):
        '''
        Transfer amount to another person's wallet         
            :param person: Person object to transfer to
            :param amount: person amount to transfer
        '''
        if not isinstance(wallet,Wallet):
            raise TypeError("person must be Person object")
        self.withdraw(amount)
        wallet.deposit(amount)