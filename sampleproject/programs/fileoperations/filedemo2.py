
def read_line_by_line_content(filepath):
    try:
        file=open(filepath, "r")
        for line in file.readlines():
            print(line,end="")

    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()


read_line_by_line_content("D:/DEMO/Test.txt")