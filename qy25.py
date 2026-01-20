class car:
          def __init__(self,brand,model):
                  self.brand=brand
                  self.model=model
          def show_details(self):
                 print( f"{self.brand} {self.model} ")
class car_ev(car):
        def __init__(self, brand, model,battery):
                super().__init__(brand, model)
                self.battery=battery
        def show_details(self):
          print( f"Ev = {self.brand} {self.model} {self.battery}")
class petrol(car):
       def __init__(self, brand, model , price):
              super().__init__(brand, model)
              self.price=price
       def show_details(self):
              print( f"petrol = {self.brand} {self.model} {self.price}")


obj=petrol("tata","nexon","1000000")
obj.show_details()
obj=car_ev("mi","S class","1500000")
obj.show_details()
