from abc import ABC, abstractmethod
from turtletypes.turtle import Turtle
from turtletypes.sighting import Sighting

class TurtleApi(ABC):

    @abstractmethod
    def get_turtles(self):
        pass

    @abstractmethod
    def insert_turtle(self, turtle : Turtle) -> int:
        pass
        
    @abstractmethod
    def insert_turtle_sighting(self, sighting : Sighting) -> int:
        pass
        
    @abstractmethod
    def close(self) -> None:
        pass