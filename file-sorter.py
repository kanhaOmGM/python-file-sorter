import os
import shutil #used to move files
from pathlib import Path

# Path to Downloads (adjust for your system)
DOWNLOADS = Path.home() / "Downloads"

# Dictionary of folders and extensions
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".m4a"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".java"],
    "Installer" : [".exe", ".msi", ".iso", ".ova"],
    "Compressed files" : [".zip",".7z"],
    "Smart files": [".csv", ".xls", ".xlsx", "xlsm", ".ppt"]
}

def organize_downloads():
    for item in DOWNLOADS.iterdir(): #iterating through the directory
        if item.is_file():
            file_ext = item.suffix.lower()
            moved = False
            for folder, extensions in FILE_TYPES.items():
                if file_ext in extensions:
                    target_dir = DOWNLOADS / folder #make target directory in download
                    target_dir.mkdir(exist_ok=True)
                    shutil.move(str(item), target_dir / item.name)
                    moved = True
                    break
            if not moved:
                # Put rest in "Others"
                target_dir = DOWNLOADS / "Others"
                target_dir.mkdir(exist_ok=True)
                shutil.move(str(item), target_dir / item.name)

if __name__ == "__main__":
    organize_downloads()
    print("Files organized successfully!")
