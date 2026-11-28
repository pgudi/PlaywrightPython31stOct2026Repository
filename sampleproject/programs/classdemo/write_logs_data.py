class Logger:
    def log(self,message,type="info"):
        try:
            file=open("D:/DEMO/LogFile.txt","a")
            file.write(type+" :- "+message)
        except IOError as e:
            print("there is an error occured during execution of File :",e)
        finally:
            file.close()


obj=Logger()
obj.log("Application has navigated the URL \n")
obj.log("There is an error occured in User Creation Page \n","error")
obj.log("User has created with bonus value \n","warning")

