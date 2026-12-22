import json
from pathlib import Path
from typing import Any, TypedDict
import copy

class DisplaySettings(TypedDict):
    font_size: int
    animations: bool
    brightness: int

class AppSettings(TypedDict):
    theme: str
    language: str
    notifications: bool
    display: DisplaySettings

def backup_corrupted_file(file_path: Path) -> bool:
    try:
        if file_path.exists():
            backup_path = file_path.with_name(f"{file_path.stem}_backup{file_path.suffix}")
            file_path.rename(backup_path)
            return True
        return False
    except OSError:
        return False

def read_json_file(file_path: Path) -> tuple[bool, Any | None]:
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return True, data

    except (OSError, json.JSONDecodeError):
        return False, None

def write_json_file(file_path: Path, data: Any, indent: int = 4, ensure_ascii: bool = False) -> bool:
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=indent, ensure_ascii=ensure_ascii)
        return True
    except (OSError, TypeError):
        return False

# original_data = {
#     "Name": "Sakibul Hoque Saki",
#     "Age": 21,
#     "Department": "Mechanical Engineering",
#     "University": "Shahjalal University of Science and Technology",
#     "Sentence": "আমি বাংলায় কথা বলি",
# }

# file_path = Path("data/students/student.json")

# # First, write the data
# write_success = write_json_file(
#     file_path,
#     original_data,
#     indent=4,
#     ensure_ascii=False
# )

# if write_success:
#     print("Data written successfully.")

#     # Then, read the data
#     read_success, retrieved_data = read_json_file(file_path)

#     if read_success:
#         print("Data read successfully:")
#         print(retrieved_data)

#         # Compare original and retrieved data
#         if original_data == retrieved_data:
#             print("Verification successful: Data matches!")
#         else:
#             print("Verification failed: Data does not match.")

#     else:
#         print("Failed to read JSON file.")

# else:
#     print("Failed to write JSON file.")


def deep_merge(defaults: AppSettings, overrides: dict) -> AppSettings:
    merged = copy.deepcopy(defaults)
    for key, value in overrides.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = copy.deepcopy(value)
    return merged

DEFAULT_SETTINGS: AppSettings = {
    "theme": "System",
    "language": "en",
    "notifications": True,
    "display": {
        "font_size": 14,
        "animations": True,
        "brightness": 80
    }
}

def load_settings(file_path: Path) -> AppSettings:
    if not file_path.exists():
        write_json_file(file_path, DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS

    success, settings = read_json_file(file_path)

    if not success:
        backup_corrupted_file(file_path)
        return DEFAULT_SETTINGS

    if isinstance(settings, dict):
        return deep_merge(DEFAULT_SETTINGS, settings)

    return DEFAULT_SETTINGS

# DEFAULT_SETTINGS = {
#     "theme": "System",
#     "display": {
#         "font_size": 14,
#         "animations": True,
#         "brightness": 80,
#         "advanced": {
#             "enabled": True,
#             "quality": "High"
#         }
#     },
#     "notifications": True
# }

# USER_SETTINGS = {
#     "theme": "Dark",
#     "display": {
#         "font_size": 18,
#         "brightness": 60,
#         "advanced": {
#             "quality": "Low"
#         }
#     }
# }

# merged_settings = deep_merge(DEFAULT_SETTINGS, USER_SETTINGS)

# print(merged_settings)


# print(load_settings(Path("data/settings.json")))

def save_settings(file_path: Path, new_settings: dict) -> bool:
    if not isinstance(new_settings, dict):
        return False

    loaded_settings = load_settings(file_path)
    merged_settings = deep_merge(loaded_settings, new_settings)

    return write_json_file(file_path, merged_settings)


print(load_settings(Path("data/settings.json")))
