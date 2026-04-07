import os

file_path = "data/docs.pdf"

if os.path.isfile(file_path):
    print(f"✅ File exists: {file_path}")
else:
    print(f"❌ File NOT found at: {file_path}")