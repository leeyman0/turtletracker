from abc import *
from turtletypes.turtle import Turtle

class TurtleApi(ABC):

    @abstractmethod
    def get_turtles(self) -> Generator[Turtle, any, None]:
        pass

    @abstractmethod
    def insert_turtle(self, turtle : Turtle) -> int:
        pass