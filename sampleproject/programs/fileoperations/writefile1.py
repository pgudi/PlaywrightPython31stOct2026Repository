
def write_content_into_file(filepath):
    try:
        file=open(filepath,"w")
        file.write("There is temple at the top of the hill.\n")
        file.write("It is a Shiva temple, Every Monday a special Pooja can be conducted here.\n")
    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

write_content_into_file("D:/DEMO/Welcome1.txt")