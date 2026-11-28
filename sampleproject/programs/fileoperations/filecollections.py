import os

def file_collections(foldername):
    try:
        files=os.listdir(foldername)
        print(files)
        for filename in files:
            fullpath=foldername+filename
            if(os.path.isfile(fullpath)==True):
                print(fullpath)
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)


file_collections("D:/DEMO/")