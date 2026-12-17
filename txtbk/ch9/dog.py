class Dog:
    """A simple attempt to model a dog"""
    def __init__(self, name, age):
        """Initialize names and age attributes"""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} sit!")

    def roll_over(self):
        """Simulat a dog rolling over"""
        print(f"{self.name} roll over!")

my_dog = Dog('Coco', 6)
your_dog = Dog('dumbass', 100000)
print(f"My dog's name is {my_dog.name}")
print(f"Your dog's name is {your_dog.name}")

print(f"My dog's age is  {my_dog.age}")
print(f"Your dog's age is  {your_dog.age}")

my_dog.sit()
my_dog.roll_over()

your_dog.sit()
your_dog.roll_over()