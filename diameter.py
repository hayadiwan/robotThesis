import sys
from networkx.algorithms import isomorphism
import networkx as nx
import numpy as np

#takes in arguments from command line (N: # of vertices, initFile = file containing initial conditions for graph)
N = int(sys.argv[1])
initFile = sys.argv[2]
directory = sys.argv[3]
close_enough = float(sys.argv[4])

#instantiated graph with N nodes
G = nx.Graph()
G.add_nodes_from([0, N])

file = open(initFile, "r")
init = file.readlines()

init = [x.strip() for x in init]

file = open(directory + "/lfPos.csv", "r")
pos = file.readlines()

pos = [x.strip() for x in pos]

#identifies leader and co-leader from initFile
index = init.index("Leader:")
splitLine = init[index+1]
leader = int(splitLine[0])
splitLine = init[index+4]
co = int(splitLine[0])

tempList = []

#read in final position set from positions file
for i in range (len(pos)-N - 1, len(pos)-1):
	splitLine = pos[i].split(",")

	if int(splitLine[1][-1]) == leader:
		tempList.append(float(splitLine[2]))
		tempList.append(float(splitLine[3]))

tempList = np.array(tempList)
origin = np.array([0, 0])

#if the leader is within the correct distance to the origin the full path has been completed
if np.linalg.norm(tempList - origin) < close_enough:
	file = open("finishedRoute.txt", "a")
	splitInit = initFile.split("/")
	file.write(splitInit[3] + "\n")

#instantiates initial adjacency matrix
table = []
index = init.index("initial distances:")

for i in range (index + 1, index + N + 1):
	splitLine = init[i].split(",")
	table.append(splitLine)

#adds edges to graph based on adjacency matrix
for i in range (N):
	for j in range (N):
		if float(table[i][j]) != 0:
			G.add_edge(i, j)

visited = [leader, co]
steps = 0

"""
constructs graph using H1 moves and records steps taken
NOTE: one step can include the addition of multiple H1 moves
i.e. if v2 and v3 can be added with starting edge01, that is ONE step
i.e. if v3 can only be added after v2 then that equates to TWO steps
"""
while len(visited) != N:
	#current keeps track of all vertices that can be added in next step
	current = []
	for i in range (N):
		if i not in visited:
			count = 0
			for j in visited:
				if G.has_edge(i, j):
					count+=1
			#if vertex i is connected to two visited vertices then it is a valid H1 move
			if count == 2:
				current.append(i)
	steps+=1
	for i in current:
		visited.append(i)

#edits initial condition file to update graph diameter (was initially calculated wrong)
index = init.index("Graph Diameter:")
init[index+1] = str(steps)

#write graph diameter to file
file = open(initFile, "w")
for i in init:
	file.write(i + "\n")
