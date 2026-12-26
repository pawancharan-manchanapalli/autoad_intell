import json
from pathlib import Path

file_path = next(Path("Raw").glob("*.json"))

data = json.loads(file_path.read_text(encoding="utf-8"))

print("File:", file_path)
print("Total ads:", len(data))
print("First ad:", data[0])
print("Available fields:", list(data[0].keys()))

                                