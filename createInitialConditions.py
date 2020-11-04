from itertools import combinations 
import sys
import networkx as nx
from networkx.algorithms import isomorphism
import numpy as np
import copy
import random
import math

class createInitialConditions:
	N = 0
	edges = 0

	def __init__(self, N, counter):
		self.counter = counter
		self.N = int(N)
		self.edges = 2*self.N - 3

		self.setup()


	def distance(self, source_xy, target_xy):
	    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
	    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
	    distance = math.sqrt(x_dist+y_dist)
	    return distance

	def setup(self):
		with open('edges.csv') as file:
		    edgeList = file.readlines()

		edgeList = [x.strip() for x in edgeList]

		total = edgeList[len(edgeList) - 1]

		count = 0
		newGraph = 0
		filenameFile = open("Filenames" + self.counter + ".txt", "w")
		for i in range (len(edgeList)-3):
			if (edgeList[i] == "new undirected graph" or edgeList[i] == "") and edgeList[i+1] != "new undirected graph":
				if edgeList[i] == "":
					count+=1
					print("empty")
				else:
					newGraph+=1

				filename = "initialCond(" + str(self.N) + ")" + "(" + str(newGraph) + ")" + str(count) + "(" + self.counter + ")" + ".csv"
				# filename = "initialCond(" + str(self.N) + ").csv"
				file = open(filename, "w")
				print(filename)
				filenameFile.write(filename + "\n")
				# filenameFile.write("\n")
				L = [[0 for m in range(self.N)] for n in range(self.N)]

				for j in range(i+1, self.edges + i + 1):
					splitList = edgeList[j].split(",")
					L[int(splitList[0])][int(splitList[1])] = 1

				# print(L)

				leaderCount = 0
				leader = 0
				co = 0

				# print(self.N)

				for j in range(len(L)):
					for k in range(len(L)):
						if L[j][k] != 0:
							leaderCount+=1
					if leaderCount == 0:
						leader = j
					elif leaderCount == 1:
						co = j
					leaderCount = 0

				# initialX = np.zeros(self.N)

				fileInit = open("randomPoints.csv", "r")

				initialX = np.zeros(self.N)
				initialY = np.zeros(self.N)

				content = fileInit.readlines()
				content = [x.strip() for x in content] 

				xInit = content[0].split(",")
				yInit = content[1].split(",")

				for i in range(self.N):
					initialX[i] = float(xInit[i])
					initialY[i] = float(yInit[i])

				# initialX = [0.02187532, 0.22500333, 0.44572785, 0.16367191]
				# initialY = [1.18925146, 1.21962259, 1.27345337, 1.29469984]

				tempX = initialX[0]
				tempY = initialY[0]

				initialX[0] = initialX[leader]
				initialX[leader] = tempX

				initialY[0] = initialY[leader]
				initialY[leader] = tempY

				file.write("initialX:\n")
				for j in range(len(initialX)):
					# if j != leader:
					# 	initialX[j] = random.uniform(-0.5, 0.5)
					# else:
					# 	initialX[j] = random.uniform(-0.2, 0.2)
					file.write(str(initialX[j]) + ",")
				file.write("\n")

				# initialY = np.zeros(self.N)

				file.write("initialY:\n")
				for j in range(len(initialY)):
					# if j != leader:
					# 	initialY[j] = random.uniform(1.2, 1.4)
					# else:
					# 	initialY[j] = random.uniform(1.0, 1.2)
					file.write(str(initialY[j]) + ",")
				file.write("\n")

				file.write("initial x distances:\n")
				for j in range(len(L)):
					for k in range(len(L)):
						if L[j][k] == 0:
							file.write(str(L[j][k]) + ",")
						else: 
							file.write(str(initialX[j] - initialX[k]) + ",")
					file.write("\n")

				file.write("\n")

				file.write("initial y distances:\n")
				for j in range(len(L)):
					for k in range(len(L)):
						if L[j][k] == 0:
							file.write(str(L[j][k]) + ",")
						else: 
							file.write(str(initialY[j] - initialY[k]) + ",")
					file.write("\n")

				file.write("\n")

				file.write("initial distances:\n")
				for j in range(len(L)):
					for k in range(len(L)):
						if L[j][k] == 0:
							file.write(str(L[j][k]) + ",")
						else:
							dist = self.distance((initialX[j], initialY[j]), (initialX[k], initialY[k]))
							file.write(str(dist) + ",")
					file.write("\n")


if __name__ == '__main__':
    createInitialConditions(sys.argv[1], sys.argv[2])