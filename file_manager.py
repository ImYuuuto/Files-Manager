import os 

def list_files():
    path = input("Enter the folder path: ").strip()
    if not path:
        print("No path has been entered")
        return
    path = os.path.normpath(path)

    if not os.path.isdir(path):
        print("the path entered not for a directory")
        return

    files = os.listdir(path)
    print("\nFiles in folder: ")
        
    for file in files:
        print(file)

def create_file():
    path = input("Enter the folder path where is should be put: ").strip()
    if not path:
        print("No path has been entered")
        return
    path = os.path.normpath(path)

    if not os.path.isdir(path):
        print("the path entered not for a directory")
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
        

def delete_file():
    path = input("Enter the folder path:").strip()
    if not path:
        print("No path has been entered")
        return
    path = os.path.normpath(path)

    if not os.path.isdir(path):
        print("the path entered not for a directory")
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

def rename_file():
    path = input("Enter the folder path:").strip()
    if not path:
        print("No path has been entered")
        return
    path = os.path.normpath(path)

    if not os.path.isdir(path):
        print("the path entered not for a directory")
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

def main():
     while True:
        print("\n=== FILE MANAGER ===")
        print("1. List files")
        print("2. Create file")
        print("3. Delete file")
        print("4. Rename file")
        print("5. Exit")

        choice = input("Choose an option: ")

        match choice:
            case "1":
                list_files()
            case "2":
                create_file()
            case "3":
                delete_file()
            case "4":
                rename_file()
            case "5":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice !!")

if __name__ == "__main__":
    main()