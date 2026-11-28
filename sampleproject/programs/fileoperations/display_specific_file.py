import os

def display_only_excelFiles(folderpath):
    files=os.listdir(folderpath)
    for file in files:
        full_path=folderpath+file
        if(os.path.isfile(full_path)==True):
            if(full_path.endswith("xlsx")):
                print(full_path)


display_only_excelFiles("D:/DEMO/")