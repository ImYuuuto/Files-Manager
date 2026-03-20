import os
import shutil

class FileManager:

    def __init__(self,path):
        self.current_path = path
    
    def list_files(self):
        files = os.listdir(self.current_path)
        print("\nFiles: ")
        try:    
            for file in files:
                full_path = os.path.join(self.current_path,file)
                if os.path.isfile(full_path):
                    print(file)
        except Exception as e:
            print(f"Error in listing files: {e}")

    def create_file(self):
        if not self.current_path:
            print("No directory selected.")
            return

        name = input("Enter file name to be created: ").strip()
        if not name:
            print("No filename entered")
            return

        full_path = os.path.join(self.current_path, name)

        if os.path.exists(full_path):
            print("File already exist!")
            return

        try:
            with open(full_path,"x") as f :
                pass
            print(f"The file {name} created successfully.")
        except PermissionError:
            print("Permission denied.")
        except Exception as e:
            print(f"Failed to create the file : {e}")

    def delete_file(self):
        if not self.current_path:
            print("No directory selected.")
            return
        
        name = input("Enter file name: ").strip()
        if not name:
            print("No filename entered")
            return

        full_path = os.path.join(self.current_path, name)

        if not os.path.isfile(full_path):
            print("File not found.")
            return
        
        try: 
            os.remove(full_path)
            print(f"File: {name} deleted.")
        except PermissionError:
            print("Permission denied")
        except Exception as e:
            print(f"Failed to delete the file : {e}")

    def rename_file(self):
        if not self.current_path:
            print("No directory selected.")
            return
        
        old_name = input("Enter the existing file name: ").strip()
        if not old_name:
            print("Old filename has not been entered")
            return
        
        new_name = input("Enter the new file name: ").strip()
        if not new_name:
            print("New filename has not been entered")
            return

        old_path = os.path.join(self.current_path,old_name)
        if not os.path.isfile(old_path):
            print("Source file not found.")
            return
        
        new_path = os.path.join(self.current_path,new_name)
        if os.path.exists(new_path):
            print("File name already exists.")
            return

        try:
            os.rename(old_path, new_path)
            print(f"the file {old_name} changed to : {new_name} successfully")
        except PermissionError:
            print("Permission denied")
        except Exception as e:
            print(f"Failed to rename the file : {e}")

    def organize_files(self):
        if not self.current_path:
            print("No directory selected.")
            return
        try:
            for file in os.listdir(self.current_path):
                full_path = os.path.join(self.current_path, file)

                if os.path.isfile(full_path):
                    if "." not in file:
                        continue
                    ext = file.split(".")[-1]

                    folder = os.path.join(self.current_path, ext)

                    if not os.path.exists(folder):
                        os.mkdir(folder)

                    shutil.move(full_path, os.path.join(folder, file))

            print("Files organized with success.")
        except PermissionError:
            print("Permission denied.")
        except Exception as e:
            print(f"Failed to organize the file : {e}")
