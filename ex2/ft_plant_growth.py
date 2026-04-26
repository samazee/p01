class Plant:
    name: str
    _height: float
    _age: int

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._age += 1


def main() -> None:
    print("=== Garden Plant Growth ===")

    rose = Plant()
    rose.name = "Rose"
    rose._height = 25.0
    rose._age = 30
    rose.show()

    starting_height = rose._height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    total_growth = rose._height - starting_height
    print(f"Growth this week: {total_growth:.1f}cm")


if __name__ == "__main__":
    main()
