
class Project:
    def __init__(self, projectname,domain,description):
        self.projectname=projectname
        self.domain=domain
        self.description=description

    def show_project_name(self):
        print("Project Name :",self.projectname)

    def show_domain_name(self):
        print("Project Domain Name :",self.domain)

    def show_project_desc(self):
        print("Project Description :",self.description)


obj=Project("Cosmos","Healthcare Domain","It deals with Medical Claims")
obj.show_project_name()
obj.show_domain_name()
obj.show_project_desc()
