class Proejct:
    def show_project_name(self, projectname):
            print("Project Name :",projectname)
    
    def show_domain_name(self, domain):
        print("Project Domain Name :",domain)

    def show_project_desc(self, description):
        print("Project Description :",description)

obj=Proejct()
obj.show_project_name("Lavendar")
obj.show_domain_name("Corporrate Actions")
obj.show_project_desc("It deals with Shares and Mutual funds")
print("-----")
obj.show_project_name("Aster")
obj.show_domain_name("Banking Domain")
obj.show_project_desc("It deals with Banks and finance")