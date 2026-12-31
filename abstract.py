from abc import ABC, abstractmethod

class Student:
    college = "SSBES College"
    
    @classmethod
    def show(cls):
        print(cls.college)
        
Student.show()