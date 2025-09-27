class Car:
    def __init__(self, name, weight, horsepower, top_speed, acceleration, engine, seats, price):
        self.name = name
        self.weight = weight
        self.horsepower = horsepower
        self.top_speed = top_speed
        self.acceleration = acceleration
        self.engine = engine
        self.seats = seats
        self.price = price
        ##how data is going to be sorted

    def __str__(self):
        return f"{self.name}: {self.price} ({self.horsepower} HP)"
        ##what information to show when printing the class

gran_tour = Car("Ford GT", 1300, 660, 216, 3.0, "twin-turbocharged EcoBoost V6", 2, "$500,000")

print(gran_tour)
## prints the car model, the price and the horsepower