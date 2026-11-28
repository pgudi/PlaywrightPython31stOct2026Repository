import os
def create_empty_file(filepath):
    try:
        file=open(filepath, "x")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()


create_empty_file("D:/DEMO/Emptyfile.txt")