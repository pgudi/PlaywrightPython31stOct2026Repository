import os

def rename_existing_folder(oldfoldername,newfoldername):
    os.rename(oldfoldername, newfoldername)

rename_existing_folder("D:/DEMO/PLAYWRIGHT","D:/DEMO/PLAYWRIGHT-NEW")