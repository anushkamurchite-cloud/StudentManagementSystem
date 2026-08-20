import json
import os


class FileHandler:
    def __init__(self, filename="students.json"):
        self.filename = filename

    def load_data(self):
        try:
            if not os.path.exists(self.filename):
                return []

            with open(self.filename, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    def save_data(self, data):
        try:
            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)

            return True

        except OSError as e:
            print(f"Error saving data: {e}")
            return False