
def read_content_from_file(filepath):
    try:
        file=open(filepath,"r")
        for line in file:
            print(line, end="")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close

read_content_from_file("D:/DEMO/Test.txt")