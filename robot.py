# Create a class
class Robot:
    # Constructor
    def __init__(self, name, color, purpose):
        self.name = name
        self.color = color
        self.purpose = purpose

    # Method to introduce the robot
    def introduce(self):
        print("Hello! My name is", self.name)
        print("My color is", self.color)
        print("My purpose is", self.purpose)


# Create an object
robot1 = Robot("Robo", "Blue", "Helping people")

# Call the method
robot1.introduce()