'''import os
os.remove("sun_copy.png")'''

'''try:
    x=4
    print(x)
except:
    print("something went wrong")'''


'''try:
    lst=[2,3,4,5,6]
    lst[6]
except:'''
        
class Employee:
    def __init__(self,name,age,salary):
       self.name=name
       self.age=age
       self.salary=salary
    def get_details(self):
        print("The Employee name is",self.name,"salary",self.salary) 

e1=Employee("vinusss",20,10000)
e2=Employee("pakkii",35,20000)
e1.get_details()
e2.get_details()          
