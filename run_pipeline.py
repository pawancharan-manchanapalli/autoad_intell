import subprocess
import sys
from pathlib import Path

project_dir = Path(__file__).resolve().parent

print("Starting AutoAd Intelligence Pipeline...")

# Step 1: Extract advertisements
# Step 1: Extract advertisements
result = subprocess.run(
    [sys.executable, "extract_ads.py"],
    cwd=project_dir,
    capture_output=True,
    text=True,
    check=False
)

print(result.stdout)

if result.returncode != 0:
    print(result.stderr)
    sys.exit(result.returncode)
print(result.stdout)

# Step 2: Capture the exact S3 key
s3_key = None

for line in result.stdout.splitlines():
    if line.startswith("S3_KEY="):
        s3_key = line.split("=", 1)[1].strip()

if not s3_key:
    raise ValueError("S3 key not found")

print("Raw file:", s3_key)

# Step 3: Transform the exact raw file
subprocess.run(
    [sys.executable, "transform_data.py", s3_key],
    cwd=project_dir,
    check=True
)

print("Complete pipeline executed successfully!")