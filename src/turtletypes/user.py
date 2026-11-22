class User:
    def __init__(self, userid : int, email : str, username : str):
        self.userid = userid
        self.email = email
        self.username = username

    def __str__(self):
        return f'Turtle(UserID={self.userid}, Email={self.email}, UserName={self.username})'
