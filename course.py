import uuid
from mentor import Mentor
from student import Student
class Resource:
    def __init__(self,title:str,description:str,content_type:str,link:str,content:str):
        '''
            constructor for create resource take:
            title: str not empty
            link: str not empty
        '''
        self.validate_title(title)
        self.validate_description(description)
        self.validate_content_type(content_type)
        self.validate_link(link)
        self.validate_content(content)
        self.__id = uuid.uuid4()
        self.__title = title
        self.__description = description
        self.__content_type = content_type
        self.__link = link
        self.__content = content
    def get_description(self):
        return self.__description
    def get_title(self):
        return self.__title
    def get_content_type(self):
        return self.__content_type
    def get_link(self):
        return self.__link
    def get_content(self):
        return self.__content
    def validate_content(self,content:str):
        if not isinstance(content,str):
            raise TypeError(f"content must be str not {type(content)}")
        return True
    def set_content(self,content:str):
        self.validate_content(content)
        self.__content = content
    def validate_link(self,link:str):
        if link.startswith("http://") == False and link.startswith("https://") == False:
            raise ValueError("link must start with http:// or https://")
        if not isinstance(link,str):
            raise TypeError(f"link must be str not {type(link)}")
        return True
    def set_link(self,link:str):
        self.validate_link(link)
        self.__link = link
    def validate_description(self,description:str):
        if not isinstance(description,str):
            raise TypeError(f"description must be str not {type(description)}")
        return True
    def set_description(self,description:str):
        self.validate_description(description)
        self.__description = description
    def set_title(self,title:str):
        self.validate_title(title)
        self.__title = title
    def set_content_type(self,content_type:str):
        self.validate_content_type(content_type)
        self.__content_type = content_type
    def validate_content_type(self,content_type:str):
        if not isinstance(content_type,str):
            raise TypeError(f"content_type must be str not {type(content_type)}")
        if content_type not in ["video","document","audio","image"]:
            raise ValueError("content_type must be one of the following: video, document, audio, image")
        return True
    def validate_title(self,title:str):
        if not isinstance(title,str):
            raise TypeError(f"title must be str not {type(title)}")
        return True
    def allocate(self):
        pass

class Course:
    def __init__(self,mentor:Mentor,title:str,price:float,max_students:int,min_students:int):
        '''
            constructor for create course take:
            mentor: Mentor object
            title: str not empty
            price: float greater than 0
        '''
        self.validate_mentor(mentor)
        self.validate_price(price)
        self.validate_min_students(min_students)
        self.validate_max_students(max_students)
        self.validate_title(title)
        self.__id = uuid.uuid4()
        self.__mentor = mentor
        self.__title = title
        self.__price = price
        self.__students = list()
        self.__resources = dict()
    def validate_mentor(self,mentor:Mentor):
        if isinstance(mentor,Mentor) == False:
            raise TypeError(f"mentor must be Mentor object not {type(mentor)}")
        return True
    def set_mentor(self,mentor:Mentor):
        self.validate_mentor(mentor)
        self.__mentor = mentor
    def validate_title(self,title:str):
        if not isinstance(title,str):
            raise TypeError(f"title must be str not {type(title)}")
        return True
    def validate_price(self,price:float):
        if isinstance(price,float) == False:
            raise TypeError(f"price must be float not {type(price)}")
        if price < 0:
            raise ValueError("price must be free or greater than 0")
        return True
    def set_price(self,price:float):
        self.validate_price(price)
        self.__price = price
    def validate_min_students(self,min_students:int):
        if isinstance(min_students,int) == False:
            raise TypeError(f"min_students must be int not {type(min_students)}")
        return True
    def validate_max_students(self,max_students:int):
        if isinstance(max_students,int) == False:
            raise TypeError(f"max_students must be int not {type(max_students)}")
        return True
    def set_min_students(self,min_students:int):
        self.validate_min_students(min_students)
        self.__min_students = min_students
    def set_max_students(self,max_students:int):
        self.validate_max_students(max_students)
        self.__max_students = max_students    
    def validate_title(self,title:str):
        if title.isalpha() == False or len(title) == 0:
            raise ValueError("title must be not empty and only alphabetic characters")
        return True
    def get_students(self):
        return self.__students
    def get_mentor(self):
        return self.__mentor
    def get_title(self):
        return self.__title
    def get_price(self):
        return self.__price
    def get_resources(self):
        return self.__resources
    def add_resource(self,resource:Resource):
        if not isinstance(resource,Resource):
            raise TypeError(f"resource must be Resource object not {type(resource)}")
        self.__resources[resource.get_title()] = resource
    def add_student(self,student:Student):
        if self.__max_students <= len(self.__students):
            return "cant add more students, max students reached"
        self.__students.append(student)
        return "student added successfully"
