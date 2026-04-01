import os
import shutil

my_folder= "C:/Users/EliteBook/Desktop/downloads"

files = os.listdir(my_folder)
images = [".jpg", ".png", ".jpeg"]
videos = [".mp4", ".mkv"]
documents = [".pdf", ".txt", ".docx"]

for file in files:
        file_path = os.path.join(my_folder, file)

        # skip folders
        if os.path.isdir(file_path):
            continue

        name, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in images:
            folder_name = "Images"
        elif ext in videos:
            folder_name = "Videos"
        elif ext in documents:
            folder_name = "Documents"
        else:
            folder_name = "Others"

        dest_path = os.path.join(my_folder, folder_name)

        if not os.path.exists(dest_path):
            os.makedirs(dest_path)

        shutil.move(file_path, os.path.join(dest_path, file))

        print(f"{file} moved to {folder_name}")