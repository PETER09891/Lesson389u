class Robot:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year

    def introduce(self):
        return f"Hello! I am {self.name}, model {self.model}, created in {self.year}."

my_robot = Robot("RoboPetz", "RX-78", 2026)

print(my_robot.introduce())