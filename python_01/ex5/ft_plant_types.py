class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float) -> None:
        self._name: str = name
        self._height: float = height
        self._days: int = days
        self._growth_rate: float = growth_rate

    def set_height(self, new_height: float, msg: bool = True) -> None:
        if (new_height >= 0):
            self._height = new_height
        else:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        if (msg is True):
            if (new_height >= 0):
                print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int, msg: bool = True) -> None:
        if (new_age >= 0):
            self._days = new_age
        else:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        if (msg is True):
            if (new_height >= 0):
                print(f"Age updated: {self._days} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def get_name(self) -> str:
        return self._name

    def get_growth_rate(self) -> float:
        return self._growth_rate

    def show(self) -> None:
        print(f"{self.get_name()}: {self.get_height():.1f}cm,", end='')
        print(f" {self.get_age()} days old")

    def age(self, x: int = -1) -> None:
        if x == -1:
            self.set_age(self.get_age() + 1)
        else:
            self.set_age(self.get_age() + x)

    def grow(self, x: float = -1) -> None:
        if x == -1:
            self.set_height(self.get_height() + self.get_growth_rate())
        else:
            if (x >= 0):
                self.set_height(self.get_height() + x)

    def cycle(self, duration: int) -> None:
        i: int = 1
        while (i <= duration):
            print(f'=== Day {i} ===')
            self.age(-1, False)
            self.grow(-1, False)
            self.show()
            i += 1
        total_growth: float = self.get_growth_rate() * duration
        print(f"Growth this week: {round(total_growth, 3)}cm")


class Flower(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, days, growth_rate)
        self._color = color
        self._bloomed = False

    def get_bloomed(self) -> bool:
        return self._bloomed

    def get_color(self) -> str:
        return self._color

    def set_bloomed(self, check: bool = True) -> None:
        self._bloomed = check

    def set_color(self, new_color: str) -> None:
        self._color = new_color

    def bloom(self) -> None:
        print(f"[asking the {self._name.lower()} to bloom]")
        if (self.get_bloomed() is False):
            self.set_bloomed(True)
            self.show()

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self.get_bloomed() is True):
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float, diameter: float) -> None:
        super().__init__(name, height, days, growth_rate)
        self._trunk_diameter = diameter

    def get_diameter(self) -> float:
        return self._trunk_diameter

    def set_diameter(self, new_d: float) -> None:
        self._trunk_diameter = new_d

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.get_diameter()}cm")

    def produce_shade(self) -> None:
        tree_name = self.get_name()
        print(f"[asking the {tree_name.lower()} to produce shade]")
        print(f"Tree {tree_name} now produces a shade of", end='')
        print(f" {self.get_height()}cm long and {self.get_diameter()}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int, growth_rate: float,
                 harvest_season: str, nutritional_value: int = 0) -> None:
        super().__init__(name, height, days, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def get_season(self) -> str:
        return self._harvest_season

    def set_season(self, new_s: str) -> None:
        self._harvest_season = new_s

    def get_n_value(self) -> int:
        return self._nutritional_value

    def set_n_value(self, new_n: int) -> None:
        self._nutritional_value = new_n

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.get_season()}")
        print(f" Nutritional value: {self.get_n_value()}")

    def cycle(self, duration: int) -> None:
        print(f"[make {self.get_name()} grow and age for {duration} days]")
        self.grow(self.get_growth_rate() * duration, False)
        self.age(duration, False)
        self.set_n_value(self.get_n_value() + duration)
        self.show()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    p1 = Flower("Rose", 15, 10, 0.1, "red")
    p1.show()
    p1.bloom()
    print("\n=== Tree")
    p2 = Tree("Oak", 200.0, 365, 0.01, 5.0)
    p2.show()
    p2.produce_shade()
    print("\n=== Vegetable")
    p3 = Vegetable("Tomato", 5.0, 10, 2.1, "April")
    p3.show()
    p3.cycle(20)
