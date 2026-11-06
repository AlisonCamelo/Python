#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self._height = height
        self._days = days
        print(f"{self.name}: {self._height}cm, {self._days} days old")

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm,"
              f"{self._days} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._days += 1

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def set_age(self, days: int) -> None:
        if days < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days
            print(f"Age updated: {days} days")


class Flower(Plant):
    def __init__(self, name: str, height:
                 float, days: int, color: str) -> None:
        super().__init__(name, height, days)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 days: int, trunk_diameter: float) -> None:
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{round(self._height, 1)}cm long and "
              f"{round(self.trunk_diameter, 1)}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, days)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> None:
        self._height += 2.1
        self.nutritional_value += 1


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    print(f"Color: {rose.color}")
    print("Rose has not bloomed yet")
    print("[asking the rose to bloom]")
    rose.show()
    print(f"Color: {rose.color}")
    rose.bloom()
    print("")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    print(f"Trunk diameter: {round(oak.trunk_diameter, 1)}cm")
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("")

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    print(f"Harvest season: {tomato.harvest_season}")
    print(f"Nutritional value: {tomato.nutritional_value}")
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
    print(f"Harvest season: {tomato.harvest_season}")
    print(f"Nutritional value: {tomato.nutritional_value}")


if __name__ == "__main__":
    ft_plant_types()
