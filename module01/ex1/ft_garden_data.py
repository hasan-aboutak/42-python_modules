class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self._height}cm, "
              f"{self._age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    ross = Plant("Ross", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    ross.show()
    sunflower.show()
    cactus.show()
