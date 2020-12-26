import sys
import pyyed

N = int(sys.argv[1])
filename = sys.argv[2]

g = pyyed.Graph()

#read in initialCond file
with open(filename) as f:
    content = f.readlines()
content = [x.strip() for x in content] 

rows, cols = (N, N) 
L = [[0 for i in range(cols)] for j in range(rows)]

#read in adjacency matrix
for i in range(len(content)):
	if content[i] == "initial distances:":
		tempIndex = 0
		for j in range (i+1, i+1+N):
			splitLine = content[j].split(",")
			for k in range (N):
				L[tempIndex][k] = float(splitLine[k]) 
			tempIndex+=1

#get intial x and y coordinate lists
splitX = content[1].split(",")
splitY = content[3].split(",")

scale = 350

#add nodes to the graph with coordinates read from initialCond file
for i in range(N):
	g.add_node(str(i), label=str(i), x=str(float(splitX[i])*scale), y=str(float(splitY[i])*scale))

#add edges based off of adjacency matrix
for i in range(N):
	for j in range(N):
		if L[i][j] != 0:
			g.add_edge(str(i), str(j))

#create the graph in networkx
z = g.get_graph()

graphFileName = filename.replace(".csv", "") + ".graphml"

#draw graph on graphml yed file
new_config_file = open(graphFileName,'w')
new_config_file.write(z)
new_config_file.close()