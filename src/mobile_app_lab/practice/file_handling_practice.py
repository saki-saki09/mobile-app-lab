import json
from pathlib import Path
from typing import Any


def read_json_file(file_path: Path) -> tuple[bool, Any | None]:
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return True, data

    except (FileNotFoundError, json.JSONDecodeError, PermissionError):
        return False, None

success, data = read_json_file(Path("data/student.json"))

if success:
    print("Successfully read:", data)
else:
    print("Could not read JSON file.")