from person import Person
from wallet import Wallet
import uuid
from course import Course ,Resource
class Student(Person):
    def __init__(self,wallet:Wallet,name:str,birthday:str):
        '''
            constructor for create student take:
            wallet: Wallet object
            name: str not empty and  only alphabetic characters
            birthday: str in format "YYYY-MM-DD" any other format will be rasie error
            grade: int between 1 and 12
        '''
        super().__init__(wallet,name,birthday)
        self.__id = uuid.uuid4()
        self.__coureses = dict()
        self.__resources = dict()
    def get_coureses(self):
        return self.__coureses
    def enroll(self,course:Course):
        '''
        Enroll student to course        
            param course: Course object
        '''
        if not isinstance(course,Course):
            raise TypeError("course must be Course object")
        self.get_wallet().transfer_to(course.get_mentor(),course.get_price())
        course.add_student(self) 
        self.__coureses[course.get_title()] = course
    def ask_for_resource(self,course:Course,resource_title:str):
        if self.__resources.get((course,resource_title)) != None:
            return f"resource {resource_title} already added to student resources"
        try:
            resource :Resource= course.get_resources().get(resource_title)
        except KeyError:
            return f"resource with title {resource_title} not found in course "
        if resource != None:
            approve = course.get_mentor().approve_resource(resource,self)
            if approve:
                self.__resources[(course,resource.get_title())]=resource
                return f"resource {resource_title} added to student resources"
            else:
                return f"resource {resource_title} not approved by mentor"
    def get_resource(self,course,resourse_title):
        if self.__resources.get(course,resourse_title) != None:
            return self.__resources.get(course,resourse_title)
        else:
            return "You do not have this resource or this resource dose not existis"
class PremiumStudent(Student):
    def __init__(self, wallet, name, birthday):
        super().__init__(wallet, name, birthday)
    def enroll(course:Course):
        if not isinstance(course,Course):
            raise TypeError("course must be Course object")
        self.get_wallet().transfer_to(course.get_mentor(),course.get_price()-(course.get_price()*(50/100)))
        course.add_student(self) 
        self.get_coureses[course.get_title()] = course