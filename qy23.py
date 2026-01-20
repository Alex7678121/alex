class Person:
          def __init__(self,name,idproof):
                  self.name=name   
                  self.idproof=idproof
          def person_details(self):
                 return f"Name = {self.name} Id = {self.idproof}"
class Student(Person):
        def __init__(self, name, idproof,education):
               super().__init__(name, idproof)
               self.education=education
        def student_details(self):
          return f"Student Name = {self.name} Qualification = {self.education} Id proof = {self.idproof}"

class Employee(Student):
       def __init__(self, name, idproof, education,jobroll,salary):
              super().__init__(name, idproof, education)
              self.jobroll=jobroll
              self.salary=salary
       def employee_details(self):
              return f" Employee Name {self.name} Qualification = {self.education} Id proof = {self.idproof} Jobroll ={self.jobroll} Salary = {self.salary}"


student1=Person("nitin","6731763173")
student1=Student("nitin","2262876889","12th")
student1=Employee("nitin","2262876889","12th","jsd","2000000")


print(student1.person_details())
print(student1.student_details())
print(student1.employee_details())
       
       

     
     
     