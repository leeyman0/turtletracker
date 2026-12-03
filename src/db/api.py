from abc import ABC, abstractmethod

from typing import Iterator, Optional

from turtletypes.turtle import Turtle
from turtletypes.sighting import Sighting
from turtletypes.user import User

class TurtleApi(ABC):

    @abstractmethod
    def get_turtles(self) -> Iterator[Turtle]:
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
        
    def insert_turtle_sighting_with_picture(self, sighting : Sighting, photo_data, mimetype, filename) -> Optional[int]:
        pass
        
    @abstractmethod
    def create_turtle_from_sighting(self, turtle : Turtle, sighting_id: int):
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
    def associate_sighting_with_turtle(self, sighting_id : int, turtle_id: int):
        pass
        
    @abstractmethod
    def get_sighting_photos(self, sighting_id : int):
        pass
        
    @abstractmethod
    def get_turtle_photo(self, turtle_id : int):
        pass
        
    @abstractmethod
    def get_turtle_sightings(self, turtle_id: int):
        pass

    @abstractmethod
    def get_turtle_photos(self, turtle_id: int):
        pass

    @abstractmethod
    def close(self) -> None:
        pass