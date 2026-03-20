import os 
from operations.list_ops import list_files
from operations.create_ops import create_file
from operations.delete_ops import delete_file
from operations.rename_ops import rename_file
from operations.organize_ops import organize_files

def main():
     while True:
        print("\n=== FILE MANAGER ===")
        print("1. List files")
        print("2. Create file")
        print("3. Delete file")
        print("4. Rename file")
        print("5. Organize a folder")
        print("6. Exit")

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
                organize_files()
            case "6":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice !!")

if __name__ == "__main__":
    main()