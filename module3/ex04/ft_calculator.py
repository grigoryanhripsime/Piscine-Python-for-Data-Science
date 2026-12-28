class calculator:
    """Calculate results for two equal-length vectors."""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Print the sum of corresponding products."""
        print("Dot product is:", sum(x * y for x, y in zip(V1, V2)))

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Print the component-wise sum."""
        print("Add Vector is :", [float(x + y) for x, y in zip(V1, V2)])

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Print the component-wise difference."""
        print("Sous Vector is:", [float(x - y) for x, y in zip(V1, V2)])
