#!/usr/bin/env python3


class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

        def display(self) -> None:
            print(f"Stats: {self.grow_count} grow, "
                  f"{self.age_count} age, {self.show_count} show")

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self._height = height
        self._days = days
        self.stats = self.Stats()

    def show(self) -> None:
        self.stats.show_count += 1
        print(f"{self.name}: {self._height}cm, {self._days} days old")

    def grow(self) -> None:
        self._height += 0.8
        self.stats.grow_count += 1

    def age(self) -> None:
        self._days += 1
        self.stats.age_count += 1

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

    @staticmethod
    def is_older_than_a_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 days: int, color: str) -> None:
        super().__init__(name, height, days)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade_count = 0

        def display(self) -> None:
            super().display()
            print(f"{self.shade_count} shade")

    stats: Stats

    def __init__(self, name: str, height: float, days: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter
        self.stats = self.Stats()

    def produce_shade(self) -> None:
        self.stats.shade_count += 1
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")


class Seed(Flower):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.bloom_count = 0

        def display(self) -> None:
            super().display()

    stats: Stats

    def __init__(self, name: str, height: float,
                 days: int, color: str, seeds: int) -> None:
        super().__init__(name, height, days, color)
        self.seeds = seeds
        self.stats = self.Stats()

    def bloom(self) -> None:
        self.stats.bloom_count += 1
        print(f"{self.name} is blooming beautifully!")


def analyze_plant(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.stats.display()


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print("Is 30 days more than a year? -> "
          f"{Plant.is_older_than_a_year(30)}")
    print("Is 400 days more than a year? -> "
          f"{Plant.is_older_than_a_year(400)}")
    print("")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(f"Color: {rose.color}")
    print("Rose has not bloomed yet")
    analyze_plant(rose)

    print("[asking the rose to grow and bloom]")
    rose._height = 23.0
    rose.stats.grow_count = 1
    rose.show()
    print(f"Color: {rose.color}")
    rose.bloom()
    analyze_plant(rose)
    print("")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(f"Trunk diameter: {oak.trunk_diameter}cm")
    analyze_plant(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    analyze_plant(oak)
    print("")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 0)
    sunflower.show()
    print(f"Color: {sunflower.color}")
    print("Sunflower has not bloomed yet")
    print(f"Seeds: {sunflower.seeds}")

    print("[make sunflower grow, age and bloom]")
    sunflower._height = 110.0
    sunflower._days = 65
    sunflower.stats.grow_count = 1
    sunflower.stats.age_count = 1
    sunflower.show()
    print(f"Color: {sunflower.color}")
    sunflower.bloom()
    sunflower.seeds = 42
    print(f"Seeds: {sunflower.seeds}")
    analyze_plant(sunflower)
    print("")

    print("=== Anonymous")
    anon = Plant.create_anonymous()
    anon.show()
    analyze_plant(anon)


if __name__ == "__main__":
    ft_garden_analytics()
