import os

def create_folders():
    folders = ["data", "models", "src"]

    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Create folder: {folder}") 