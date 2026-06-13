import argparse

from models.user import User
from models.project import Project
from models.task import Task

from utils.storage import load_data, save_data

parser = argparse.ArgumentParser(
    description="Project Management CLI"
)

subparsers = parser.add_subparsers(dest="command")

add_user = subparsers.add_parser(
    "add-user"
)

add_user.add_argument(
    "--name",
    required=True
)

add_user.add_argument(
    "--email",
    required=True
)

add_project = subparsers.add_parser(
    "add-project"
)

add_project.add_argument(
    "--title",
    required=True
)

add_project.add_argument(
    "--description",
    required=True
)

add_project.add_argument(
    "--due-date",
    required=True
)

add_task = subparsers.add_parser(
    "add-task"
)

add_task.add_argument(
    "--title",
    required=True
)

args = parser.parse_args()

if args.command == "add-user":

    user = User(
        args.name,
        args.email
    )

    print("User created:")
    print(user)

elif args.command == "add-project":

    project = Project(
        args.title,
        args.description,
        args.due_date
    )

    print("Project created:")
    print(project)

elif args.command == "add-task":

    task = Task(args.title)

    print("Task created:")
    print(task)
