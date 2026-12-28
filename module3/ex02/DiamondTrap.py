from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Inherit both families' traits with Baratheon taking precedence."""

    def get_eyes(self) -> str:
        """Read the eye color."""
        return self.eyes

    def set_eyes(self, color: str) -> None:
        """Change the eye color."""
        self.eyes = color

    def get_hairs(self) -> str:
        """Read the hair color."""
        return self.hairs

    def set_hairs(self, color: str) -> None:
        """Change the hair color."""
        self.hairs = color

    eye_color = property(get_eyes, set_eyes)
    hair_color = property(get_hairs, set_hairs)
