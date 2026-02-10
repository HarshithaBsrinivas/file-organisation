import os
import shutil

folder_path = input("Enter folder path: ")

files = os.listdir(folder_path)

for file in files:
    if file.endswith(".jpg") or file.endswith(".png"):
        os.makedirs(os.path.join(folder_path, "Images"), exist_ok=True)
        shutil.move(
            os.path.join(folder_path, file),
            os.path.join(folder_path, "Images", file)
        )

    elif file.endswith(".pdf"):
        os.makedirs(os.path.join(folder_path, "Documents"), exist_ok=True)
        print(f"Moved {file} → {folder_name}")
        shutil.move(
        

            os.path.join(folder_path, file),
            os.path.join(folder_path, "Documents", file)
        )
print("Files organized successfully!")
