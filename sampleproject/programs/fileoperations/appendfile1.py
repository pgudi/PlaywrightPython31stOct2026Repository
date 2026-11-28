
def append_content_file(filepath):
    try:
        file=open(filepath, "a")
        file.write("It is a First Append content. \n")
        file.write("It is a Second Append content. \n")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

append_content_file("D:/DEMO/Welcome1.txt")