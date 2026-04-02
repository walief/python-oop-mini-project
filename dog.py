class Dog:
    """Simple example of instance state and behavior."""

    species = "Canis familiaris"

    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def __str__(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}"

    def speak(self, sound):
        return f"{self.name} says {sound}"


class ChowChow(Dog):
    """Specific breed example using inheritance."""

    def __init__(self, name, age):
        super().__init__(name, age, breed="Chow Chow")

    def speak(self, sound="gruff"):
        return f"{self.name} (the Chow Chow) says {sound}"
