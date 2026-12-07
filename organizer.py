from pathlib import Path
import shutil

# Locate the test folder
incoming_folder = Path("duplicate_test/incoming")
output_folder = Path("duplicate_test/organised")

# Define our file categories
file_categories = {
    "Documents": [".pdf", ".docx",".pptx", ".txt", ".xlsx", ".xls "],
    "Images": [".jpg", ".jpeg", ".png"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv"],
    "Code": [".py", ".html"]
}
# Create the main output folder
output_folder.mkdir(exist_ok=True)

# create folders for each category
for folder_name in file_categories:
    folder_path = output_folder / folder_name
    folder_path.mkdir(exist_ok=True)
    print(f"created folder: {folder_name}")

# Check whether the folder exists
if incoming_folder.exists():

    # Inspect each item in the folder
    for file in incoming_folder.iterdir():

        # Check whether the item is a file
        if file.is_file():

            # Get the file extension
            extension = file.suffix.lower()

            # Give the file a default category
            category = "Others"

            # Search for the matching category
            for folder_name, extensions in file_categories.items():

                if extension in extensions:
                    category = folder_name
                    break

            # Create the destination folder path 
            destination_folder = output_folder / category

            # Create the destination folder if necessary
            destination_folder.mkdir(exist_ok=True) 
   
            # Create the original destination path
            destination = destination_folder / file.name

            # Start counting duplicate filenames
            counter = 1

            #Check whether the filename already exists
            while destination.exists():
                new_name = f"{file.stem}_{counter}{file.suffix}"
                destination = destination_folder / new_name
                counter += 1

            # Move files
            shutil.move(str(file), str(destination))
            print(f"Moved: {file.name} --> {category}")

else:
    print("Incoming folder does not exist.");
  