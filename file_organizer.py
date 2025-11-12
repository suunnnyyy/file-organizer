import os
import shutil

def organize_files(folder_path):
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        # Skip folders
        if file_name == "file_organizer.py":
            continue

        # Get file extension
        _, ext = os.path.splitext(file_name)
        ext = ext[1:]  # remove dot

        if not ext:
            continue

        # Create folder for extension
        folder_name = os.path.join(folder_path, ext.upper() + "_Files")
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        # Move file
        shutil.move(file_path, os.path.join(folder_name, file_name))

    print("✅ Files organized successfully!")

# Example usage
path = input("Enter the folder path you want to organize: ")
organize_files(path)
