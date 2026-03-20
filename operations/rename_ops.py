import os
from utils import directory_validation

def rename_file():
    path = directory_validation()
    if not path:
        return
    
    old_name = input("Enter the existing file name: ").strip()
    if not old_name:
        print("Old filename has not been entered")
        return
    
    new_name = input("Enter the new file name: ").strip()
    if not new_name:
        print("New filename has not been entered")
        return

    full_path = os.path.join(path,old_name)
    if not os.path.exists(full_path):
        print("Error: file not found.")
        return
    if not os.path.isfile(full_path):
        print("Source file not found.")
        return
    
    new_full_path = os.path.join(path,new_name)
    if os.path.exists(new_full_path):
        print("Error: new file name already exists.")
        return

    try:
        os.rename(full_path, new_full_path)
        print(f"the file {old_name}changed to : {new_name} successfully")
    except PermissionError:
        print("Permission denied")
    except Exception as e:
        print(f"Failed to rename the file : {e}")