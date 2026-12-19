from abc import ABC, abstractmethod


class Character(ABC):
    """Define the state shared by all characters."""

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Store the character's name and initial life status."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self) -> None:
        """Mark this character as dead."""
        self.is_alive = False


class Stark(Character):
    """Represent a member of House Stark."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Stark with the shared character state."""
        super().__init__(first_name, is_alive)
