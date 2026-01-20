class car:
          count=0
          def __init__(self,brand,model):
                  self.brand=brand
                  self.model=model
                  car.count+=1
          def show_details(self):
                print (f"{self.brand} {self.model} total objects={car.count}")
class car_ev(car):
        def __init__(self, brand, model,battery):
                super().__init__(brand, model)
                self.battery=battery
        def show_details(self):
            print (f"Ev = {self.brand} {self.model} {self.battery} total objects= {car.count}")
class petrol(car):
       def __init__(self, brand, model , price):
              super().__init__(brand, model)
              self.price=price
              
       def show_details(self):
              print(f"petrol = {self.brand} {self.model} {self.price} total objects= {car.count}")



obj=car_ev("mi","S class",1500000)
obj=petrol("mi","S class",1500000)
obj.show_details()
