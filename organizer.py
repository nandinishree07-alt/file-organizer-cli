import os
import shutil

# Folder path to organize
folder_path = input("Enter folder path to organize: ")

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

# Check if folder exists
if not os.path.exists(folder_path):
    print("❌ Folder does not exist.")

else:
    # Get all files
    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, extension = os.path.splitext(file)

        moved = False

        # Check file category
        for folder_name, extensions in file_types.items():

            if extension.lower() in extensions:

                # Create category folder
                destination_folder = os.path.join(folder_path, folder_name)

                os.makedirs(destination_folder, exist_ok=True)

                # Move file
                shutil.move(file_path, os.path.join(destination_folder, file))

                print(f"✅ Moved: {file} → {folder_name}")

                moved = True
                break

        if not moved:
            print(f"⚠️ Skipped: {file}")

    print("\n🎉 File organization completed!")