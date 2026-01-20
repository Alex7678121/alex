class Movie:
    def __init__(self, name, year, price):
        self.name = name.lower()  
        self.year = year
        self.price = price

    def details(self):
        if self.name == "kgf":
            return f"name = {self.name}, year = 2020, price = 700"
        elif self.name == "bahubali":
            return f"name = {self.name}, year = 2019, price = 800"
        elif self.name == "border":
            return f"name = {self.name}, year = 1997, price = 500"
        else:
            return "Movie not found."


name = input("Enter movie name: ")
m = Movie(name, None, None)
print(m.details())

