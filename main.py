import os 
from file_manager import FileManager 
from folder_manager import FolderManager

def set_directory():
    try:
        path = input("Enter working directory: ").strip()

        if not os.path.isdir(path):
            print("Invalid directory")
            return None

        return path
    except Exception as e:
        print(f"Error: {e}")

def folder_menu(folder_m):
    while True:
        print("\n=== Folder Manager ===")
        print("1. Create folder")
        print("2. Delete folder")
        print("3. Rename folder")
        print("4. Back")

        choice = input("Choose: ")

        match choice:
            case "1":
                folder_m.create_folder()
            case "2":
                folder_m.delete_folder()
            case "3":
                folder_m.rename_folder()
            case "4":
                break
            case _:
                print("Invalid choice")

def file_menu(file_m):
    while True:
        print("\n=== File Manager ===")
        print("1. List files")
        print("2. Create file")
        print("3. Delete file")
        print("4. Rename file")
        print("5. Organize files")
        print("6. Back")

        choice = input("Choose: ")

        match choice:
            case "1":
                file_m.list_files()
            case "2":
                file_m.create_file()
            case "3":
                file_m.delete_file()
            case "4":
                file_m.rename_file()
            case "5":
                file_m.organize_files()
            case "6":
                break
            case _:
                print("Invalid choice")

def change_path():
    path = set_directory()
    if not path:
        return
    try:
        file_m = FileManager(path)
        folder_m = FolderManager(path)
        return [file_m, folder_m]
    except Exception as e:
        print(f"Error: in making the objects: {e}")

def main():
    list_objects = change_path()
    file_m = list_objects[0]
    folder_m = list_objects[1]
    
    while True:
        print("\n=== Welcome to Express MANAGER ===")
        print("1. Manage folders.")
        print("2. Manage files.")
        print("3. Change directory.")
        print("4. Exit.")

        choice = input("Choose an option: ")

        match choice:
            case "1":
                folder_menu(folder_m)
            case "2":
                file_menu(file_m)
            case "3":
                list_objects = change_path()
                file_m = list_objects[0]
                folder_m = list_objects[1]
            case "4":
                print("Thank you and Goodbye.")
                break
            case _:
                print("Invalid choice !!")

if __name__ == "__main__":
    main()