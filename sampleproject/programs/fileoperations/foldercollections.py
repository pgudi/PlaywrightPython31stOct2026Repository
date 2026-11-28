import os

def folder_collections(folderpath):
    folders=os.listdir(folderpath)
    for folder in folders:
        full_path=folderpath+folder
        if(os.path.isdir(full_path)==True):
            print(full_path)

folder_collections("D:/DEMO/")