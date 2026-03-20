import os
from utils import directory_validation

def delete_file():
    path = directory_validation()
    if not path:
        return
    
    name = input("Enter file name: ").strip()
    if not name:
        print("No filename entered")
        return

    full_path = os.path.join(path, name)

    if not os.path.exists(full_path):
        print("File not found.")
        return

    if not os.path.isfile(full_path):
        print("Error : the path doesn't lead to a regular file (Ex: Folder)")
        return
    
    try: 
        os.remove(full_path)
        print(f"The file {name} was deleted")
    except PermissionError:
        print("Permission denied")
    except Exception as e:
        print(f"Failed to delete the file : {e}")
