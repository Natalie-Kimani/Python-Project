# Project Management CLI Tool

A Python-based Command-Line Interface (CLI) application for managing users, projects, and tasks.  
This project demonstrates Object-Oriented Programming (OOP), modular design, file persistence using JSON, and automated testing with pytest.

---

##  Features

-Create and manage users
-Assign multiple projects to users
-Add tasks to projects
-Mark tasks as completed
-Persistent data storage using JSON
-Pretty CLI output using Rich
-Unit testing with pytest
-Modular and scalable architecture

---

## Project Structure

---

## Installation

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

## Usage

python main.py add-user --name Alex --email alex@gmail.com

python main.py add-project --user Alex --title "CLI Tool"

python main.py add-task --project "CLI Tool"

python main.py complete-task --project "CLI Tool" --task "Parser"

## Testing

pytest
