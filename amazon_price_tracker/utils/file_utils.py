import os

def create_folders():
    os.makedirs("output", exist_ok=True)
    os.makedirs("output/screenshots", exist_ok=True)
    os.makedirs("output/logs", exist_ok=True)

