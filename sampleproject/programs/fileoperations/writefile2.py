
def file_overwrite_content(filepath):
    try:
        file=open(filepath,"w")
        file.write("Lotus is a national flower of India. \n")
        file.write("Mango is a King of all availalbe Fruits. \n")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

file_overwrite_content("D:/DEMO/sample.txt")