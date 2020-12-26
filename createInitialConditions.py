from itertools import combinations 
import sys, math, copy
import numpy as np

class createInitialConditions:
	N = 0
	edges = 0

	def __init__(self, N, counter):
		self.counter = counter
		self.N = int(N)
		self.edges = 2*self.N - 3

		self.setup()

	#finds distance between two points
	def distance(self, source_xy, target_xy):
	    x_dist = math.pow(source_xy[0] - target_xy[0], 2)
	    y_dist = math.pow(source_xy[1] - target_xy[1], 2)
	    distance = math.sqrt(x_dist+y_dist)
	    return distance

	#writes initial positions to file
	def initialPosWrite(self, initial, name, file):
		file.write(name + ":\n")
		for i in range(len(initial)):
			file.write(str(initial[i]) + ",")
		file.write("\n")

	#writes difference between x and y coordinates to file
	#i.e. robot0 x coord has a difference of +5 from robot1 x coord 
	def distancesWrite(self, title, L, initial, file):
		file.write(title + ":\n")
		for j in range(len(L)):
			for k in range(len(L)):
				if L[j][k] == 0:
					file.write(str(L[j][k]) + ",")
				else: 
					file.write(str(initial[j] - initial[k]) + ",")
			file.write("\n")
		file.write("\n")

	#identifies leader and co-leader from matrix
	def findLeaderAndCo(self, L):
		count = 0
		leader = 0
		co = 0

		#goes through adjacency matrix and if the row has only one value then it is co leader (no values = leader)
		for j in range(len(L)):
			for k in range(len(L)):
				if L[j][k] != 0:
					count+=1
			if count == 0:
				leader = j
			elif count == 1:
				co = j
			count = 0

		return leader, co

	def setup(self):
		#reads in file
		with open('edges.csv') as file:
		    edgeList = file.readlines()
		edgeList = [x.strip() for x in edgeList]

		newGraph = 0

		#directedList has the names of all the initialCond that are created in this python file
		directedList = open("Filenames" + self.counter + ".txt", "w")
		for i in range (len(edgeList)-3):
			if (edgeList[i] == "new undirected graph" or edgeList[i] == "") and edgeList[i+1] != "new undirected graph":
				if edgeList[i] != "":
					newGraph+=1

				L = [[0 for m in range(self.N)] for n in range(self.N)]

				#read in edges and create standard adjacency matrix with just 1s and 0s
				for j in range(i+1, self.edges + i + 1):
					splitList = edgeList[j].split(",")
					x = int(splitList[0])
					y = int(splitList[1])
					L[x][y] = 1

				#find leader and co-leader indices
				leader, co = self.findLeaderAndCo(L)

				#create initialCond file
				filename = "initialCond_edge" + str(leader) + str(co) + "_graph" + str(newGraph) + "_" + str(self.counter) + ".csv"
				file = open(filename, "w")
				directedList.write(filename + "\n")

				#open file with starting coordinates
				if int(sys.argv[3]) == 1: #not random (polygon) case
					fileInit = open("polygonPoints.csv", "r")
				else: #random case
					fileInit = open("randomPoints.csv", "r")

				#reads in starting coordinates
				content = fileInit.readlines()
				content = [x.strip() for x in content] 

				#puts initial coordinates into lists
				initialX = content[0].split(",")
				initialY = content[1].split(",")

				#converts initial coordinates to float
				for i in range(self.N):
					initialX[i], initialY[i] = float(initialX[i]), float(initialY[i])

				#swaps the "slightly ahead" position to the leader spot in the array (leader should be slightly ahead in Robotarium)
				initialX[0], initialX[leader] = initialX[leader], initialX[0]
				initialY[0], initialY[leader] = initialY[leader], initialY[0]

				#writes initial coordinates to file
				self.initialPosWrite(initialX, "initialX", file)
				self.initialPosWrite(initialY, "initialY", file)

				#writes x/y distances to file
				self.distancesWrite("initial x distances", L, initialX, file)
				self.distancesWrite("initial y distances", L, initialY, file)

				#writes graph diameter, leader, co-leader to initialCond file
				file.write("Graph Diameter:\n")
				file.write("0\n")

				file.write("\nLeader:\n")
				file.write(str(leader) + "\n")

				file.write("\nCo-leader:\n")
				file.write(str(co) + "\n\n")

				#writes initial distances between (x, y) coordinates for every graph edge to initialCond file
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
