
def read_content_write_content(existingfilefile, newfilename):
    try:
        file=open(existingfilefile,"r")
        file2=open(newfilename,"w")
        for line in file:
            file2.write(line)
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()
        file2.close()

read_content_write_content("D:/DEMO/Test.txt","D:/DEMO/TestNew.txt")