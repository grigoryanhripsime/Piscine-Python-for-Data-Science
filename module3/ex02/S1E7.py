from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Set the character's state and Baratheon traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __repr__(self) -> str:
        """Show the family and physical traits."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __str__(self) -> str:
        """Display the same traits when printed."""
        return repr(self)


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Set the character's state and Lannister traits."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __repr__(self) -> str:
        """Show the family and physical traits."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __str__(self) -> str:
        """Display the same traits when printed."""
        return repr(self)

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create an instance of the class that received the call."""
        return cls(first_name, is_alive)
