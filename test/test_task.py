from models.project import Project
from models.task import Task


def test_project_has_tasks():

    project = Project(
        "CLI Tool",
        "Build project manager",
        "2026-07-01"
    )

    task1 = Task("Create CLI")
    task2 = Task("Add JSON")

    project.add_task(task1)
    project.add_task(task2)

    assert len(project.tasks) == 2