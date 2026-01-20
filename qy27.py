class bikes:
      def __init__(self,brand,model,price):
         self.brand = brand
         self.model = model
         self.__price = price
      def info(self):
         return f"Brand={self.brand} Model ={self.model} "
      def get_info(self):
          return f"Normal price = {self.__price}"
      def set_info(self,new_price):
          if new_price>0:
              self.__price=new_price
          else:
              print("price cannot be negative")
car=bikes("Pulsar","ns",130000)          
print(car.brand)
print(car.model)
car.set_info(2130000)
print(car.get_info())


