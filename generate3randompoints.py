import random 
import sys
import numpy as np

class generate3randompoints:
	def __init__(self, N):
		self.N = int(N)
		self.edges = 2*self.N - 3

		initialX = np.zeros(self.N)

		for j in range(len(initialX)):
			if j != 0:
				initialX[j] = random.uniform(-0.5, 0.5)
			else:
				initialX[j] = random.uniform(-0.2, 0.2)

		initialY = np.zeros(self.N)

		for j in range(len(initialY)):
			if j != 0:
				initialY[j] = random.uniform(1.2, 1.4)
			else:
				initialY[j] = random.uniform(1.0, 1.2)

		file = open("randomPoints.csv", "w")

		for i in range(self.N):
			file.write(str(initialX[i]) + ",")
		file.write("\n")
		for i in range(self.N):
			file.write(str(initialY[i]) + ",")

		print(initialX)
		print(initialY)

if __name__ == '__main__':
    generate3randompoints(sys.argv[1])