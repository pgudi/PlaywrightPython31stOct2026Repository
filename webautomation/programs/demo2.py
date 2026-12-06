# Named function
def multiply(x,y):
    result=(x * y)
    print("Multiply Result :",result)

multiply(12,10)
print("------------------")

# lambda function
xx=lambda x,y:(result:=(x * y), print("multiply Result :",result))
xx(15,10)