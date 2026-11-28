
def read_account_number_demo(filename):
    try:
        file=open(filename)
        for line in file:
            if('=' in line):
                result=line.split("=")
                print(result[1])

    except IOError as e:
        print("There is an error occured during reading the content from File :",e)
    finally:
        file.close()

read_account_number_demo("D:/DEMO/TestNew1.txt")