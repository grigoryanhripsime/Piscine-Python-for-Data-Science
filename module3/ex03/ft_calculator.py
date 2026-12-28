class calculator:
    """Apply scalar operations to a running vector."""

    def __init__(self, vector: list[float]):
        """Start with a copy of the input vector."""
        self.vector = vector.copy()

    def __add__(self, object: float) -> None:
        """Add a scalar to every component."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object: float) -> None:
        """Multiply every component by a scalar."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object: float) -> None:
        """Subtract a scalar from every component."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object: float) -> None:
        """Divide each component, leaving the vector unchanged on zero."""
        if object == 0:
            print("Error: division by zero")
            return
        self.vector = [x / object for x in self.vector]
        print(self.vector)
