# class Student:
#     name="pravin"
#     age=23
    
# s1 = Student()
# print(s1.name)
# print(s1.age)


# #Encapsulation 

# class Bank: 
#     def __init__(self):
#         self.__balance = 1000
        
#     def show_balance(self):
#         print(self.__balance)
        
# b = Bank()
# b.show_balance()


# class Student:
#     def __init__(self):
#         self.__marks = 80
        
# s = Student()

# s.__marks = 95

# print(s._Student__marks)
# print(s.__marks)


class Parent:
    def __init__(self,name):
        self.name = name 
        
class Child(Parent):
    def show(self):
        print(self.name)
        
ch = Child("pravin")
ch.show()
