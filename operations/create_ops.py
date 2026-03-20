import os
from utils import directory_validation

def create_file():
    path = directory_validation()
    if not path:
        return

    name = input("Enter file name to be created: ").strip()
    if not name:
        print("No filename entered")
        return

    full_path = os.path.join(path, name)

    if os.path.exists(full_path):
        print("File already exist!")
        return

    try:
        with open(full_path,"x") as f :
            pass
        print(f"The file {name} has been created successfully")
    except PermissionError:
        print("Permission denied")
    except Exception as e:
        print(f"Failed to create the file : {e}")