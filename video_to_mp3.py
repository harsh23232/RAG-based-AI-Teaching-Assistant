# Converts videos from the videos folder to mp3 files in the audios folder.
import os
import subprocess
from pathlib import Path


def clean_title(file_name):
    title = Path(file_name).stem
    safe_chars = []

    for char in title:
        if char.isalnum() or char in (" ", "-", "_"):
            safe_chars.append(char)

    return " ".join("".join(safe_chars).split())


os.makedirs("audios", exist_ok=True)
files = sorted(os.listdir("videos"))

for index, file in enumerate(files, start=1):
    tutorial_number = f"{index:02d}"
    file_name = clean_title(file)
    output_path = f"audios/{tutorial_number}_{file_name}.mp3"

    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", output_path], check=True)
