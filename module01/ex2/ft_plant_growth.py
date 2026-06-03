class Plant:
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate_per_day: float) -> None:
        self._name: str = name
        self._height: float = height
        self._age_in_days: int = age_in_days
        self._growth_rate_per_day: float = growth_rate_per_day

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {round(self._height, 1)}cm, "
              f"{self._age_in_days} days old")

    def _grow(self) -> None:
        self._height += self._growth_rate_per_day

    def _age(self) -> None:
        self._age_in_days += 1

    def age_by_day(self) -> None:
        self._age()
        self._grow()


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    ross = Plant("Ross", 25, 30, 0.8)
    ross.show()
    for d in range(1, 8):
        print(f"=== Day {d} ===")
        ross.age_by_day()
        ross.show()
    print(f"Growth this week: {round(ross._height - 25, 1)}cm")
