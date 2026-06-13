from models.user import User
from models.project import Project


def test_user_has_projects():

    alex = User(
        "Alex",
        "alex@gmail.com"
    )

    project1 = Project(
        "CLI Tool",
        "Build project manager",
        "2026-07-01"
    )

    project2 = Project(
        "Portfolio",
        "Personal website",
        "2026-08-01"
    )

    alex.add_project(project1)
    alex.add_project(project2)

    assert len(alex.projects) == 2