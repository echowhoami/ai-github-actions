from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class AnimalFactory:
    def get_animal(self, animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        else:
            raise ValueError(f"Unknown animal type: {animal_type}")

if __name__ == "__main__":
    factory = AnimalFactory()

    dog = factory.get_animal("dog")
    cat = factory.get_animal("cat")

    print(f"Dog says: {dog.speak()}")
    print(f"Cat says: {cat.speak()}")
