#Write programs for illustrating the concepts knowledge representation systems frames (using concepts of class). 
# Base Frame: Animal 
class Animal: 
    def __init__(self, name, sound, movement): 
        self.name = name              # slot: name 
        self.sound = sound            # slot: sound 
        self.movement = movement      # slot: movement 
    def speak(self): 
        print(f"The {self.name} says {self.sound}.") 
    def move(self): 
        print(f"The {self.name} moves by {self.movement}.") 
# Subframe: Dog inherits from Animal 
class Dog(Animal): 
    def __init__(self, breed): 
        super().__init__("Dog", "bark", "walking") 
        self.breed = breed            # slot: breed 
    def info(self): 
        print(f"It is a {self.breed} dog.") 
# Subframe: Bird inherits from Animal 
class Bird(Animal): 
    def __init__(self, species): 
        super().__init__("Bird", "chirp", "flying") 
        self.species = species        # slot: species 
    def info(self): 
        print(f"It is a {self.species} bird.") 
# Testing the Frame-based system 
dog = Dog("Labrador") 
bird = Bird("Parrot") 
dog.speak() 
dog.move() 
dog.info() 
print("----") 
bird.speak() 
bird.move() 
bird.info()