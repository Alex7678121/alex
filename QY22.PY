class car:
          def __init__(self,brand,model):
                  self.brand=brand
                  self.model=model
          def details(self):
                 return f"{self.brand} {self.model} "
class car_ev(car):
        def __init__(self, brand, model,battery):
                super().__init__(brand, model)
                self.battery=battery
        def show_details(self):
          return f"Ev = {self.brand} {self.model} {self.battery}"

class petrol(car):
       def __init__(self, brand, model , price):
              super().__init__(brand, model)
              self.price=price
       def show(self):
              return f"petrol = {self.brand} {self.model} {self.price}"

a=car_ev("huawai","s","50000mh")
b=petrol("mercedes","Gls","3000000")

print(a.show_details())
print(b.show())