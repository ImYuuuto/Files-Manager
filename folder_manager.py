import os
import shutil

class FolderManager:

    def __init__(self, path):
        self.current_path = path
    
    def create_folder(self):
        if not self.current_path:
            print("No directory selected.")
            return

        name = input("Enter folder name to be created: ").strip()
        if not name:
            print("No folder found.")
            return

        full_path = os.path.join(self.current_path, name)

        if os.path.exists(full_path):
            print("Folder already exist!")
            return

        try:
            os.mkdir(full_path)
            print(f"The folder {name} created with success.")
        except PermissionError:
            print("Permission denied.")
        except Exception as e:
            print(f"Failed to create the file : {e}")

    def delete_folder(self):
        name = input("Enter folder name to delete: ").strip()
        full_path = os.path.join(self.current_path,name)

        if not os.path.isdir(full_path):
            print("Folder not found.")
            return
        
        try: 
            os.rmdir(full_path)
            print(f"Folder deleted.")
        except PermissionError:
            print("Permission denied")
        except Exception as e:
            print(f"Failed to delete the file : {e}")

    def rename_folder(self):
        if not self.current_path:
            print("No directory selected.")
            return
        
        old_name = input("Enter the existing folder name: ").strip()
        if not old_name:
            print("Folder not found.")
            return
        
        new_name = input("Enter the new folder name: ").strip()
        if not new_name:
            print("No name registered.")
            return

        old_path = os.path.join(self.current_path,old_name)
        if not os.path.isdir(old_path):
            print("Source file not found.")
            return
        
        new_path = os.path.join(self.current_path,new_name)
        if os.path.exists(new_path):
            print("Folder name exists.")
            return

        try:
            os.rename(old_path, new_path)
            print(f"the file {old_name} changed to : {new_name} successfully")
        except PermissionError:
            print("Permission denied")
        except Exception as e:
            print(f"Failed to rename the file : {e}")