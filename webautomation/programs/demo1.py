# without lambda representation

def display(cityname):
    print("city Name :",cityname)

display("California")

# lambda representation
show=lambda cityname:print("city Name :",cityname)
show("Boston")

# lambda representation with more two parameters
show1=lambda cityname, statename:(print("City Name :",cityname), print("State Name :",statename))

show1("Mysore","Karanataka")