class Restaurant:
    """A simple representation of a restauraunt"""
    def __init__(self, name, cuisine):
        """Initialize name and cuisine type"""
        self.name = name
        self.cuisine = cuisine

    def explain(self):
        """Explain what the restaurant is"""
        print(f"Welcome to restaurant {self.name}, where we serve {self.cuisine}")

    def open(self):
        """Open the virtual restauraunt"""
        print(f"WELCOME TO {self.name.upper()} WE ARE NOW OPEN!")

chinese = Restaurant('Din Tai Fung', 'xiao long bao')
mexican = Restaurant('El Torito', 'mexican')
american = Restaurant('Subway', 'american')

chinese.explain()
mexican.explain()
american.explain()


class User:
    def __init__(self, fn, ln, age, location):
        """Initialize the attributes"""
        self.fn = fn
        self.ln = ln
        self.age = age
        self.location = location

    def greet_user(self):
        print(f"Hello {self.fn} {self.ln}!")
    
    def describe_user(self):
        print(f"Information {self.fn} {self.ln} {self.age} {self.location}")

david = User('david', 'calderon', 23, 'orange')
dyan = User('dyan', 'jaime', 23, 'tustin')
jose = User('jose', 'martinez', 23, 'corona')

david.describe_user()
david.greet_user()

dyan.describe_user()
dyan.greet_user()

jose.describe_user()
jose.greet_user()