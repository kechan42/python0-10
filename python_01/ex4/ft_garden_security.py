class Plant:
    def __init__(self, name: str, height: float,
                 days: int, growth_rate: float) -> None:
        self._name: str = name
        self._height: float = height
        self._days: int = days
        self._growth_rate: float = growth_rate

    def set_height(self, new_height: float):
        if (new_height >= 0):
            self._height = new_height
            print(f"Height updated: {self._height}cm")
        else:
            print(f"{self._name}: Error: height can't be negative")
            print("Height update rejected")

    def set_age(self, new_age: int):
        if (new_age >= 0):
            self._days = new_age
            print(f"Age updated: {self._days} days")
        else:
            print(f"{self._name}: Error: age can't be negative")
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def get_name(self) -> str:
        return self._name

    def get_growth_rate(self) -> float:
        return self._growth_rate

    def age(self) -> None:
        self.set_age(self.get_age() + 1)

    def grow(self) -> None:
        self.set_height(self.get_height() + self.get_growth_rate())

    def show(self) -> None:
        print(f"{self.get_name()}:", end='')
        print(f" {self.get_height():.1f}cm, {self.get_age()} days old")

    def cycle(self, duration) -> None:
        i: int = 1
        while (i <= duration):
            print(f'=== Day {i} ===')
            self.age()
            self.grow()
            self.show()
            i += 1
        total_growth: float = self.get_growth_rate() * duration
        print(f"Growth this week: {round(total_growth, 3)}cm")


if __name__ == "__main__":
    print("=== Garden Security System")
    p1 = Plant("Rose", 15.0, 10, 0.8)
    print("Created: ", end='')
    p1.show()
    print()

    p1.set_height(25)
    p1.set_age(30)
    print()

    p1.set_height(-42)
    p1.set_age(-42)
    print()

    print("Current state: ", end='')
    p1.show()
