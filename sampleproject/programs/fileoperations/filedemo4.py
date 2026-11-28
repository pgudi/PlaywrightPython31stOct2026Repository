
def read_content_without_loop(filepath):
    try:
        file=open(filepath,"r")
        print(file.readline(),end="")
        print(file.readline(),end="")
        print(file.readline(),end="")
        print(file.readline(),end="")
        print(file.readline(),end="")
        print(file.readline(),end="")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

read_content_without_loop("D:/DEMO/Test.txt")