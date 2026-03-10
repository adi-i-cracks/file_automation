"""
demo_test.py
============
Creates a sample messy folder and runs the File Organizer Bot on it.
Use this to test and demonstrate the bot working end-to-end.
"""

import os
import tempfile
from pathlib import Path
import sys

# Add parent dir to path
sys.path.insert(0, str(Path(__file__).parent))

# Create dummy test files
def create_test_files(folder: Path):
    test_files = [
        "vacation_photo.jpg",
        "profile_picture.png",
        "project_report.pdf",
        "invoice_jan.pdf",
        "notes.txt",
        "budget_2024.xlsx",
        "main.py",
        "index.html",
        "song.mp3",
        "tutorial_video.mp4",
        "data_backup.zip",
        "config.json",
        "random_file.xyz",
    ]
    for name in test_files:
        (folder / name).touch()
    print(f"✅ Created {len(test_files)} test files in: {folder}\n")


if __name__ == "__main__":
    # Create a temporary messy folder
    test_dir = Path("test_messy_folder")
    test_dir.mkdir(exist_ok=True)
    create_test_files(test_dir)

    print("─" * 50)
    print("Running File Organizer Bot (Sort by Type)...")
    print("─" * 50)
    os.system(f"python organizer.py {test_dir}")

    print("\n─" * 50)
    print("Folder structure after organizing:")
    print("─" * 50)
    organized = test_dir / "Organized"
    for folder in sorted(organized.iterdir()):
        if folder.is_dir():
            files = list(folder.iterdir())
            print(f"  📁 {folder.name}/")
            for f in files:
                print(f"       └── {f.name}")
