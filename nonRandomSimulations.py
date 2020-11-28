from planar import Polygon
import random 
import numpy as np
import sys
import math

def distance(source_xy, target_xy):
    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
    distance = math.sqrt(x_dist+y_dist)
    return distance

N = int(sys.argv[1])

radiusRand = random.uniform(-0.5, 0.5)

square = Polygon.regular(N, radius=radiusRand, center=(0,1), angle=360/N)

square = np.array(square)

# print(square)

initialX = np.zeros(N)
initialY = np.zeros(N)

minDist = 9999999
zeroIndex = -1

for i in range(N):
	x = square[i][0]
	y = square[i][1]
	initialX[i] = x
	initialY[i] = y

	dist = distance((x, y), (0, -0.8))
	if dist < minDist:
		minDist = dist
		zeroIndex = i

# tempX = initialX[0]
# tempY = initialY[0]

# initialX[0] = initialX[zeroIndex]
# initialY[0] = initialY[zeroIndex]

# initialX[zeroIndex] = tempX
# initialY[zeroIndex] = tempY

file = open("polygonPoints.csv", "w")

for i in range(N):
	file.write(str(initialX[i]) + ",")
file.write("\n")
for i in range(N):
	file.write(str(initialY[i]) + ",")


