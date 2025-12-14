from person import Person
from wallet import Wallet

class Mentor(Person):
    def __init__(self,wallet:Wallet,name:str,birthday:str,subject:str):
        '''
            constructor for create mentor take:
            wallet: Wallet object
            name: str not empty and  only alphabetic characters
            birthday: str in format "YYYY-MM-DD" any other format will be rasie error
            subject: str not empty
        '''
        super().__init__(wallet,name,birthday)
        self.validate_subject(subject)
        self.__subject = subject
    def validate_subject(self,subject):
        if subject.isalpha() == False or len(subject) == 0:
            raise ValueError("subject must be not empty and only alphabetic characters")
        if subject not in ["Math","Async Python","Data Structures"]:
            raise ValueError("subject must be one of the following: Math,Async Python,Data Structures")
        return True
    def set_subject(self,subject):
        self.validate_subject(subject)
        self.__subject = subject 
    def approve_resource(self,resource,student):
        given_resource =  input(f"Do you approve the resource '{resource}' for student '{student}'? (yes/no): ")
        if given_resource.lower() == 'yes':
            return True
        else:
            return False
