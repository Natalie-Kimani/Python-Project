import json
import os

DATABASE = "data/database.json"


def load_data():

    if not os.path.exists(DATABASE):
        return {"users": []}

    try:
        with open(DATABASE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):

    try:
        with open(DATABASE, "w") as file:
            json.dump(data, file, indent=4)

    except Exception as error:
        print("Error saving:", error)