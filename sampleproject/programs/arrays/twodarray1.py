import numpy as np

x=np.array([
    [10,20,30],
    [40,50,60]
])

print(x)
# Read Elements
for i in range(0, len(x)):
    for j in range(0, x[i].size):
        print(x[i][j], end="  ")
    print()