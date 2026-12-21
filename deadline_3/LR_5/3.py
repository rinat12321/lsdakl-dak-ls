class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def make_sound(self) -> None:
        print("Животное издает звук")


class Dog(Animal):
    def make_sound(self) -> None:
        print("Гав!")


class Cat(Animal):
    def make_sound(self) -> None:
        print("Мяу!")


def animal_chorus(animals: list[Animal]) -> None:
    for animal in animals:
        animal.make_sound()


animals = [Dog("Sharik"), Cat("Matroskin")]
animal_chorus(animals)
