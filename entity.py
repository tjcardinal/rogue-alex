class Entity:
    """
    Generic object to represent players, enemies, items, etc.
    """

    def __init__(self, x: int, y: int, char: str, color: tuple[int, int, int]):
        self.x: int = x
        self.y: int = y
        self.char: str = char
        self.color: tuple[int, int, int] = color

    def move(self, dx: int, dy: int) -> None:
        self.x += dx
        self.y += dy
