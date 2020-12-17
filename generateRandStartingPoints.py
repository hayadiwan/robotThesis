import random, sys
import numpy as np

"""
generateRandStartingPoints.py generates random (x,y) coords for each vertex
"""
class generateRandStartingPoints:
	def __init__(self, N):
		#N = number of vertices in graph
		self.N = int(N)

		#initialX -> x coordinates, initialY -> y coordinates
		initialX = np.zeros(self.N)
		initialY = np.zeros(self.N)

		#generates random (x, y) values for every vertex
		for j in range(N):
			if j != 0:
				initialX[j] = random.uniform(-0.5, 0.5)
				initialY[j] = random.uniform(0.5, 0.9)
			else:
				#the first position of the array will have coordinates slightly ahead of the rest
				#NOTE: the "slightly ahead points" won't necessarily stay in spot 0 (this is just a placeholder)
				#they are moved in createInitialConditions.py based on which vertex is the leader
				initialX[j] = random.uniform(-0.2, 0.2)
				initialY[j] = random.uniform(0.5, 0.7)

		#writes generated x and y coordinates to file
		file = open("randomPoints.csv", "w")
		for i in range(self.N):
			file.write(str(initialX[i]) + ",")
		file.write("\n")
		for i in range(self.N):
			file.write(str(initialY[i]) + ",")

if __name__ == '__main__':
    generateRandStartingPoints(sys.argv[1])