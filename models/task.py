class Task:

    id_counter = 1

    def __init__(self, title, assigned_to="Unassigned"):
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return f"{self.id} - {self.title} ({self.status})"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }