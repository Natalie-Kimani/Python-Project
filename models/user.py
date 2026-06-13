from .person import Person

class User(Person):

    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)

        self.id = User.id_counter
        User.id_counter += 1

        self.projects = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if len(value) < 2:
            raise ValueError("Name too short")
        self._name = value

    def add_project(self, project):
        self.projects.append(project)

    def __str__(self):
        return f"{self.id} - {self.name}"