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
            self.age()
            self.grow()
            self.show()
            i += 1
        total_growth: float = self.get_growth_rate() * duration
        print(f"Growth this week: {round(total_growth, 3)}cm")

    @staticmethod
    def year_old(age: int) -> bool:
        if (age > 365):
            return True
        else:
            return False

    @classmethod
    def anon_plant(cls, name: str = "Unknown plant", height: float = 0.0,
                   days: int = 0, growth_rate: float = 0.0,
                   color: str = "None") -> "Plant":
        if (color != "None"):
            return cls(name, height, days, growth_rate, color)
        else:
            return cls(name, height, days, growth_rate)

    class Stats:
        def __init__(self, name: str = 0, grow_c: int = 0
                     age_c: int = 0, show_c: int = 0) -> None:
            self._name: str = name
            self._grow_c: int = grow_c
            self._age_c: int = age_c
            self._show_c: int = show_c

        def get_grow_c(self) -> int:
            return self._grow_c

        def get_age_c(self) -> int:
            return self._age_c

        def get_show_c(self) -> int:
            return self._show_c

        def increment_grow_c(self) -> None:
            self._grow_c += 1

        def increment_age_c(self) -> None:
            self._age_c += 1

        def increment_show_c(self) -> None:
            self._show_c += 1

        def display_counts(self) -> None:
            print(f"[statistics for {self.get_name()}]")
            print(f"Stats: {self.get_grow_c()} grow, ", end='')
            print(f"{self.get_age_c()} age, {self.get_show_c()} show")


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
        if (self.get_bloomed() is False):
            self.set_bloomed(True)

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self.get_bloomed() is True):
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float,
                 color: str) -> None:
        super().__init__(name, height,
                         days, growth_rate, color, bloomed)
        self._seeds = 0

    def get_seeds(self) -> int:
        return self._seeds

    def set_seeds(self, n: int) -> None:
        self._seeds = n

    def bloom(self) -> None:
        super().bloom()
        if (self._bloomed is True):
            self.set_seeds(42)

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.get_seeds()}")


class Tree(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, diameter: float) -> None:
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
        x = super().get_height()
        tree_name = self.get_name()
        print(f"[asking the {tree_name.lower()} to produce shade]")
        print(f"Tree {tree_name} now produces a shade of", end='')
        print(f" {x}cm long and {self.get_diameter()}cm wide.")

    class Stats(Plant.Stats):
        def __init__(self, name: str) -> None:
            super().__init__(name, grow_c, age_c, show_c)
            self._name = name
            self._shade_c: int = 0

        def get_shade_c(self) -> int:
            return self._shade_c

        def increment_shade_c(self) -> None:
            self._shade_c += 1

        def display_counts(self) -> None:
            print(f"[statistics for {self.get_name()}]")
            print(f"Stats: {self.get_grow_c()} grow, ", end='')
            print(f"{self.get_age_c()} age, {self.get_show_c()} show")
            print(f" {self.get_shade_c()} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float, harvest_season: str,
                 nutritional_value: int) -> None:
        super().__init__(name, height, days, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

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
        self.grow(self.get_growth_rate() * duration)
        self.age(duration)
        self.set_n_value(self.get_n_value() + duration)
        self.show()


def show_stats(stats: Stats) -> None:
    stats.display_counts()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old ===")
    print(f"Is 60 days older than a year -> {Plant.year_old(60)}")
    print(f"Is 500 days older than a year -> {Plant.year_old(500)}")

    print("\n=== Flower")
    p1 = Flower("Rose", 15, 10, 8, "red")
    p1_s = p1.Stats(p1.get_name())
    p1.show()
    p1_s.increment_show_c()
    show_stats(p1_s)
    print(f"[asking the {p1.get_name().lower()} to grow and bloom]")
    p1_s.increment_grow_c()
    p1.bloom()
    p1.grow()
    p1.show()
    p1_s.increment_show_c()
    show_stats(p1_s)

    print("\n=== Tree")
    p2 = Tree("Oak", 200.0, 365, 0.01, 5.0)
    p2_s = p2.Stats(p2.get_name())
    p2.show()
    p2_s.increment_show_c()
    show_stats(p2_s)
    p2.produce_shade()
    p2_s.increment_shade_c()
    show_stats(p2_s)

    print("\n=== Seed")
    p3 = Seed("Sunflower", 80, 45, 30, "yellow")
    p3_s = p3.Stats(p3.get_name())
    p3.show()
    p3_s.increment_show_c()
    print(f"[make {p3.get_name()} grow, age and bloom]")
    p3.bloom()
    p3.grow()
    p3_s.increment_grow_c()
    p3.age(20)
    p3_s.increment_age_c()
    p3.show()
    p3_s.increment_show_c()
    show_stats(p3_s)

    print("\n=== Anonymous")
    p4 = Plant.anon_plant()
    p4.show()
    p4_s = p4.Stats(p4.get_name())
    p4_s.increment_show_c()
    show_stats(p4_s)
