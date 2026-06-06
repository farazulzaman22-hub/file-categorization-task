#Task-1
import os
import shutil
from datetime import datetime

folder_path = r"D:\Interenship\Qwetrum Internship\Week-1 Task"

# Extensions list
images = [".jpg", ".jpeg", ".png", ".gif"]

documents = [".pdf", ".doc", ".docx", ".txt"]

videos = [".mp4", ".avi", ".mkv"]

folders = ["Images", "Documents", "Videos", "Others"]

for folder in folders:
        os.makedirs(
        os.path.join(folder_path, folder),
        exist_ok=True
        )

print("Folders created successfully!")


def write_log(message):
    with open("moves_log.txt", "a") as log:

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log.write(f"[{current_time}] {message}\n")


# Summary
summary = {
    "Images": 0,
    "Documents": 0,
    "Videos": 0,
    "Others": 0
}

write_log("Program Started")

print("Log Created")

for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):

        ext = os.path.splitext(file)[1].lower()

        if ext in images:
            destination = "Images"

        elif ext in documents:
            destination = "Documents"

        elif ext in videos:
            destination = "Videos"

        else:
            destination = "Others"

        source = file_path

        target = os.path.join(
            folder_path,
            destination,
            file
        )

        try:

            if os.path.exists(target):
                raise FileExistsError

            shutil.move(source, target)

            summary[destination] += 1

            write_log(f"{file} moved to {destination}")

        except FileExistsError:

            write_log(f"{file} already exists")

        except PermissionError:

            write_log(f"Permission denied for {file}")

        except Exception as e:

            write_log(str(e))

            print("\nSummary")

for folder, count in summary.items():
    print(f"{folder}: {count}")