import sys
from networkx.algorithms import isomorphism
import networkx as nx

N = int(sys.argv[1])
initFile = sys.argv[2]

G = nx.Graph()
G.add_nodes_from([0, N])

file = open(initFile, "r")
init = file.readlines()

init = [x.strip() for x in init]

index = init.index("Leader:")
# indices = [i for i, s in enumerate(content) if 'OVERALL:' in s]

splitLine = init[index+1]
leader = int(splitLine[0])

splitLine = init[index+4]
co = int(splitLine[0])

table = []
index = init.index("initial distances:")

for i in range (index + 1, index + N + 1):
	splitLine = init[i].split(",")
	table.append(splitLine)

for i in range (N):
	for j in range (N):
		if float(table[i][j]) != 0:
			G.add_edge(i, j)

# print(G.edges())

visited = [leader, co]

steps = 0
while len(visited) != N:
	current = []
	for i in range (N):
		if i not in visited:
			count = 0
			for j in visited:
				if G.has_edge(i, j):
					count+=1
			if count == 2:
				current.append(i)
	steps+=1
	for i in current:
		visited.append(i)

index = init.index("Graph Diameter:")
init[index+1] = str(steps)

file = open(initFile, "w")

for i in init:
	file.write(i + "\n")

