import os
import shutil
from utils import directory_validation

def organize_files():
    path = directory_validation()
    if not path:
        return
    try:
        for file in os.listdir(path):
            full_path = os.path.join(path, file)

            if os.path.isfile(full_path):
                ext = file.split(".")[-1]

                folder = file.path.join(path, ext)

                if not os.path.exists(folder):
                    os.mkdir(folder)

                shutil.move(full_path, os.path.join(folder, file))
                
        print("Files organized with success.")
    except PermissionError:
        print("Permission denied.")
    except Exception as e:
        print(f"Failed to delete the file : {e}")

    