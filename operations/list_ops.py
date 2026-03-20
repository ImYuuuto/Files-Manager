import os
from utils import directory_validation

def list_files():
    path = directory_validation()
    if not path:
        return

    files = os.listdir(path)
    print("\nFiles in folder: ")
        
    for file in files:
        print(file)