import random
import math
num_points = 10000
pointscircle=0
for i in range(num_points):
   x = random.uniform(0, 1)
   y = random.uniform(0, 1)
   if x**2 + y**2 < 1:
      pointscircle+=1
pi1= 4 * pointscircle/num_points
pi= math.pi
print(f"calculated value of π: {pi1}")
print(f"value of π from math library:{pi}")
print(f"difference:{pi - pi1}")

