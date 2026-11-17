# Corresponds to a DTO class in Java Spring

# Looks like a very barebones class. 
class Turtle:
    def __init__(self, id, name, gender='?'):
        self.turtle_id = id
        self.turtle_name = name
        self.gender = gender

    def __str__(self):
        return f'Turtle(id={self.turtle_id}, name={self.turtle_name}, gender={self.gender})'
