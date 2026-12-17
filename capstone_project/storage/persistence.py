
import json
from pathlib import Path


class JSONStorage:
    def __init__(self, filename="data/app_data.json"):
        self.filepath = Path(filename)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

    def save_data(self, data: dict):
        try:
            with self.filepath.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            print("Data berhasil disimpan.")

        except OSError as error:
            print(f"Gagal menyimpan data: {error}")

    def load_data(self):
        try:
            if not self.filepath.exists():
                return {}

            with self.filepath.open("r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError:
            print("Format file JSON tidak valid.")
            return {}

        except OSError as error:
            print(f"Gagal membaca data: {error}")
            return {}
