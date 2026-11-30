#Reads and writes the JSON file
import json
import os

from exceptions import StorageError


class JSONStorage:
    def __init__(self, filepath="data/accounts.json"):
        self.filepath = filepath

    def load(self):
        """Return a list of account dicts (empty list if no file yet)."""
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            raise StorageError(
                f"{self.filepath} is corrupted. Fix or delete it and try again.")
        except OSError as e:
            raise StorageError(f"Could not read data file: {e}")

    def save(self, records):
        """Write safely: write to a temp file first, then replace the original."""
        folder = os.path.dirname(self.filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)
        temp_path = self.filepath + ".tmp"
        try:
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(records, f, indent=2)
            os.replace(temp_path, self.filepath)
        except OSError as e:
            raise StorageError(f"Could not save data: {e}")