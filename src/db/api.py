from abc import ABC, abstractmethod
from turtletypes.turtle import Turtle
from turtletypes.sighting import Sighting
from turtletypes.user import User

class TurtleApi(ABC):

    @abstractmethod
    def get_turtles(self):
        pass
        
    @abstractmethod
    def get_turtles_for_sighting_association(self):
        pass

    @abstractmethod
    def insert_turtle(self, turtle : Turtle) -> int:
        pass
        
    @abstractmethod
    def insert_turtle_sighting(self, sighting : Sighting) -> int:
        pass
        
    @abstractmethod
    def authenticate_user(self, username : str) -> int:
        pass
        
    @abstractmethod
    def get_username_by_id(self, uuid : int) -> str:
        pass
        
    @abstractmethod
    def get_all_unassociated_sightings(self):
        pass
        
    @abstractmethod
    def get_all_unassociated_sightings_with_username(self):
        pass

    @abstractmethod
    def close(self) -> None:
        pass