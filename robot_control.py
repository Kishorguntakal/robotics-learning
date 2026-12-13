class Robot:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery

    def status(self):
        print("Robot:", self.name)
        print("Battery:", self.battery, "%")

robot1 = Robot("Rover", 90)
robot1.status()
