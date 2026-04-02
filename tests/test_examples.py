import io
import unittest
from contextlib import redirect_stdout

from demo import DemoClass
from dog import Dog, ChowChow
from pizza import Pizza
from point import Point
from showcase import build_report


class DemoClassTests(unittest.TestCase):
    def test_instance_method_returns_self(self):
        demo = DemoClass()

        label, instance = demo.instance_method()

        self.assertEqual(label, "instance method called")
        self.assertIs(instance, demo)

    def test_class_and_static_methods(self):
        self.assertEqual(DemoClass.class_method(), ("class method called", DemoClass))
        self.assertEqual(DemoClass.static_method(), ("static method called",))


class DogTests(unittest.TestCase):
    def test_string_and_speak(self):
        dog = Dog("Pepper", 7, "Labrador")

        self.assertEqual(str(dog), "Pepper is a 7-year-old Labrador")
        self.assertEqual(dog.speak("arf"), "Pepper says arf")

    def test_chow_chow_inheritance(self):
        chow = ChowChow("Barnaby", 2)
        self.assertEqual(str(chow), "Barnaby is a 2-year-old Chow Chow")
        self.assertEqual(chow.speak(), "Barnaby (the Chow Chow) says gruff")
        self.assertEqual(chow.speak("ruff"), "Barnaby (the Chow Chow) says ruff")


class PizzaTests(unittest.TestCase):
    def test_factory_methods_and_mutation(self):
        pizza = Pizza.prosciutto()
        pizza.add_topping("basil")
        pizza.remove_topping("ham")

        self.assertEqual(pizza.toppings, ["mozzarella", "tomatoes", "basil"])

    def test_brooklyn_factory(self):
        pizza = Pizza.brooklyn()
        self.assertEqual(pizza.toppings, ["mozzarella", "tomato sauce", "pepperoni"])

    def test_size_lookup(self):
        self.assertEqual(Pizza.get_size_in_inches("large"), 16)
        self.assertEqual(Pizza.get_size_in_inches("party"), "Unknown size")


class PointTests(unittest.TestCase):
    def test_point_initialization(self):
        output = io.StringIO()
        with redirect_stdout(output):
            point = Point(8, 13)

        self.assertEqual(point.x, 8)
        self.assertEqual(point.y, 13)
        self.assertEqual(repr(point), "Point(x=8, y=13)")
        self.assertIn("1. Create a new instance of Point.", output.getvalue())
        self.assertIn("2. Initialize the new instance of Point.", output.getvalue())


class ShowcaseTests(unittest.TestCase):
    def test_showcase_report_contains_each_example(self):
        output = io.StringIO()
        with redirect_stdout(output):
            report = build_report()

        self.assertIn("DemoClass", report)
        self.assertIn("Dog", report)
        self.assertIn("Pizza", report)
        self.assertIn("Point", report)
        self.assertTrue(any("created: Point(x=3, y=4)" in line for line in report))
        self.assertIn("1. Create a new instance of Point.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
