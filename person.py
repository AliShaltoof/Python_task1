from abc import ABC, abstractmethod
import uuid
from datetime import datetime
from wallet import Wallet
class Person(ABC):
    def __init__(self,wallet:Wallet,name:str,birthday:str):
        '''
            constructor for create person take:
            wallet: Wallet object
            name: str not empty and  only alphabetic characters
            birthday: str in format "YYYY-MM-DD" any other format will be rasie error
        '''

        self.validate_date(birthday)
        self.validate_name(name)
        self.validate_arguments(wallet,name,birthday)
        self.__id = uuid.uuid4()
        self.__wallet = wallet
        self.__name = name
        self.__birthday = birthday
    def validate_date(self,birthday:str):
        birthday_list = birthday.split("-")
        if len(birthday_list) != 3:
            raise ValueError("birthday must be in format YYYY-MM-DD")
        if birthday_list[0].isdigit() == False or birthday_list[1].isdigit() == False or birthday_list[2].isdigit() == False:
            raise ValueError("cant include non numeric characters in birthday")
        if int(birthday_list[1]) < 1 or int(birthday_list[1]) > 12:
            raise ValueError("month must be between 1 and 12")
        if int(birthday_list[2]) < 1 or int(birthday_list[2]) > 31:
            raise ValueError("day must be between 1 and 31")
        if int(birthday_list[0]) < 1900 or int(birthday_list[0]) > datetime.now().year:
            raise ValueError("year must be between 1900 and current year")
        return True
    def validate_name(self,name:str):
        if name.isalpha() == False or len(self.name) == 0:
            raise ValueError("name must be not empty and only alphabetic characters")
        return True
    def validate_arguments(self,wallet:Wallet,name:str,birthday:str):
        if isinstance(wallet,Wallet) == False:
            raise TypeError(f"wallet must be Wallet object not {type(wallet)}")
        if isinstance(name,str) == False:
            raise TypeError(f"name must be str not {type(name)}")
        if isinstance(birthday,str) == False:
            raise TypeError(f"birthday must be str not {type(birthday)}")
    def get_wallet(self):
        return self.__wallet