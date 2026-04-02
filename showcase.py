"""Command-line demo for the example classes in this mini-project."""

from demo import DemoClass
from dog import Dog, ChowChow
from pizza import Pizza
from point import Point


def build_report():
    """Return human-readable demo output for all example classes."""
    demo = DemoClass()
    dog = Dog("Fido", 4, "mixed-breed")
    chow = ChowChow("Barnaby", 2)
    brooklyn = Pizza.brooklyn()
    point = Point(3, 4)

    return [
        "DemoClass",
        f"  instance: {demo.instance_method()[0]}",
        f"  class: {DemoClass.class_method()[0]}",
        f"  static: {DemoClass.static_method()[0]}",
        "Dog",
        f"  species: {Dog.species}",
        f"  summary: {dog}",
        f"  speak: {dog.speak('woof')}",
        "ChowChow",
        f"  species: {ChowChow.species}",
        f"  summary: {chow}",
        f"  speak: {chow.speak()}",
        "Pizza",
        f"  preset: {brooklyn!r}",
        f"  medium diameter: {Pizza.get_size_in_inches('medium')} inches",
        "Point",
        f"  created: {point!r}",
    ]


def main():
    for line in build_report():
        print(line)


if __name__ == "__main__":
    main()
