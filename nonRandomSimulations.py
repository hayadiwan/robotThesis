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

#generates polygon style (x, y) coordinates
#if a larger polygon is desired change the radiusRand variable to have a larger range/be a larger number
radiusRand = random.uniform(-0.2, 0.2)
polygon = Polygon.regular(N, radius=radiusRand, center=(0,0), angle=360/N)
polygon = np.array(polygon)

initialX = np.zeros(N)
initialY = np.zeros(N)

minDist = 9999999
zeroIndex = -1

#find spot in array that is closest to bottom of simulator (make sure one robot is in front)
for i in range(N):
	x = polygon[i][0]
	y = polygon[i][1]
	initialX[i] = x
	initialY[i] = y

	dist = distance((x, y), (0, -0.8)) 
	if dist < minDist:
		minDist = dist
		zeroIndex = i

#swaps closest value found about to 0th position in array 
initialX[0], initialX[zeroIndex] = initialX[zeroIndex], initialX[0]
initialY[0], initialY[zeroIndex] = initialY[zeroIndex], initialY[0]

file = open("polygonPoints.csv", "w")

for i in range(N):
	file.write(str(initialX[i]) + ",")
file.write("\n")
for i in range(N):
	file.write(str(initialY[i]) + ",")


