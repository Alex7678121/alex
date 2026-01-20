class bikes:
     def __init__(self,brand,model,price):
          self.brand = brand
          self.model = model
          self.price = price
     def info(self):
          return f"{self.brand} {self.model} {self.price}"
#      
my_car=bikes("bajaj","rs200","170000")

print(my_car.info())
print(my_car.brand)
print(my_car.model)
print(my_car.price)

# class bikes:
        #   def __init__(self):
                #   self.brand = input("enter brand:")
                #   self.modal = input("enter model:")
                #   self.price = input("enter price :")    
        #   def printDetails(self):
                #   return f"{self.brand} {self.modal} {self.price}"

# kartik = bikes() 
# print(kartik.printDetails())


