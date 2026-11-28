
def write_multiple_lines(filepath):
    try:
        file=open(filepath,"w")
        list=["Line 1 \n", "Line 2 \n","Line 3 \n","Line 4 \n","Line 5 \n"]
        file.writelines(list)
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

write_multiple_lines("D:/DEMO/writemuliplelines.txt")