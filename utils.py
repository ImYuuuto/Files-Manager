import os

def directory_validation():
    path = input("Enter the folder path: ").strip()
    if not path:
        print("No path has been entered")
        return
    path = os.path.normpath(path)

    if not os.path.isdir(path):
        print("the path entered not for a directory")
        return None
    
    return path