
def read_complete_content(filepath):
    try:
        file=open(filepath,"r")
        content=file.read()
        print(content)
    except IOError as e:
        print("There is an error occured during read content from File :",e)
    finally:
        file.close()
    

read_complete_content("D:/DEMO/Test.txt")