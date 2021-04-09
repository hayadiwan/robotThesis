from itertools import combinations 
import sys
import networkx as nx
from networkx.algorithms import isomorphism
import numpy as np
import copy

class graphyGraph:
	N = 0
	numAdd = 0
	storedList = []

	def __init__(self, N):
		self.N = int(N)
		self.getAllGraph(self.N)

	#return False if currentGraph is not isomorphic to any previous graph; True otherwise
	def checkUndirectedIsomorphic(self, currentEdgeList, nonIsoGraphList):
		# print(len(nonIsoGraphList))

		#create empty networkx graph that we are currently looking at
		currentGraph = nx.Graph()
		currentGraph.add_edges_from(currentEdgeList)

		#compare current graph to all previous non-isomorphic undirected graphs
		for prevGraph in nonIsoGraphList:
			GM = isomorphism.GraphMatcher(prevGraph, currentGraph)

			#if isomorphic return return true
			if GM.is_isomorphic():
				return (nonIsoGraphList, True)
			
		#at this point, current graph is not isomorphic to any previous graphs
		#add graph to list of non-isomorphic undirected graphs
		nonIsoGraphList.append(currentGraph)
		return (nonIsoGraphList, False)

	def checkDirectedIsomorphic(self, currentEdgeList, nonIsoDirectedGraphList):
		#create empty networkx graph that we are currently looking at
		currentGraph = nx.DiGraph()
		currentGraph.add_edges_from(currentEdgeList)

		#compare current graph to all previous non-isomorphic undirected graphs
		for prevGraph in nonIsoDirectedGraphList:
			DiGM = isomorphism.DiGraphMatcher(prevGraph, currentGraph)

			#if isomorphic return return true
			if DiGM.is_isomorphic():
				return (nonIsoDirectedGraphList, True)
			
		#at this point, current graph is not isomorphic to any previous graphs
		#add graph to list of non-isomorphic undirected graphs
		nonIsoDirectedGraphList.append(currentGraph)
		return (nonIsoDirectedGraphList, False)

	def checkCycle(self, directed, N):
		#constructs directed graph
		G = nx.DiGraph(directed)

		#gets all cycles from directed graph
		cycles = list(nx.simple_cycles(G))

		#if len(cycles) is 0 there were no
		if len(cycles) == 0:
			return False
		else:
			print("cycle")
			return True

	def updateDegree(self, N, temp, finished):
		outDegree = {}

		for i in range(N):
			outDegree[i] = 0

		#if the vA is connected to vB and vB has been visited then increase the out degree of vA
		for i in temp: 
			if i[1] in finished:
				outDegree[i[0]]+=1

		return outDegree

	def updateFinished(self, outDegree, finished, N):
		#goes through vertices and counts which ones have 2 outgoing edges
		for i in range(N):
			if outDegree[i] == 2 and i not in finished:
				finished.append(i)

		return finished

	#return False if H1 construction does not exist; True otherwise
	def checkH1Construction(self, prevFin, finished):
		#prevFin = list before next inductive step
		#finished = list after next inductive step

		#by H1 construction, at least one vertex is added at each inductive step
		#so if a vertex is added len(finished) should not equal len(prevFin)
		if len(prevFin) == len(finished):
			return False

		return True

	def countWrong(self, outDegree, N, leader, co_leader):
		#goes through vertices and checks to see whether there is an unfinished follower
		#unfinished follower is one that doesn't have out-degree = 2
		for i in range(N):
			if outDegree[i] != 2 and i != leader and i != co_leader:
				return False
		return True
		
	def directedMatrix(self, undirectedEdgeList, N):
		outDegree = dict.fromkeys(range(N),0)
		allDirectedFormations = []

		#go through all starting edges
		# print(undirectedEdgeList)
		for i in undirectedEdgeList:
			#consider starting edge and it's reverse
			for k in range (2):
				directed = []
				finished = []

				#try both directions of starting edge to ensure getting all possible combinations
				if k == 0:
					leader = i[0]
					co_leader = i[1]
				else:
					leader = i[1]
					co_leader = i[0]

				#leader and co-leader start finished
				finished.append(leader)
				finished.append(co_leader)

				#goes through all neighbors of leader and co-leader and reverses edges
				for j in undirectedEdgeList:
					if j[0] == leader or (j[0] == co_leader and j[1] != leader):
						directed.append((j[1], j[0]))
						outDegree[j[1]]+=1
					else:
						directed.append(j)

				#update out-degree of each vertex and finished list
				outDegree = self.updateDegree(N, directed, finished)
				finished = self.updateFinished(outDegree, finished, N)

				prevFin = []
				#while there is still an unfinished vertex and while a new vertex is added @ every inductive step, continue
				while self.countWrong(outDegree, N, leader, co_leader) == False and self.checkH1Construction(prevFin, finished) == True:
					prevFin = copy.copy(finished)
					# outDegree = self.updateDegree(N, directed, finished)
					# finished = self.updateFinished(outDegree, finished, N)

					#point edges towards finished vertices
					for j in directed:
						if j[0] in finished and j[1] not in finished:
							directed[directed.index(j)] = (j[1], j[0])
							outDegree[j[1]]+=1

							if outDegree[j[1]] == 2:
								finished.append(j[1])

					#update out-degrees and finished vertices after current inductive step is complete
					outDegree = self.updateDegree(N, directed, finished)
					finished = self.updateFinished(outDegree, finished, N)
								
				#either the while loop ends successfully or there was no H1 construction
				#if H1 construction exists and while loop ended successfully, add formation to list
				if self.checkH1Construction(prevFin, finished) == True:
					allDirectedFormations.append(directed)

		#return allDirectedFormation -> list of all directed graphs under one undirected graph
		# print(len(allDirectedFormations))
		return allDirectedFormations

	def inductiveGenerationH1Graphs(self, N):
		N = int(N)
		baseVertexList = []
		edgeLists = []
		filename = "n" + str(N-1) + ".csv"
		newVertex = N-1

		baseVertexList = list(range(0, N-1))

		#gets all combinations of 2 vertices (0, n-1)
		comb = list(combinations(baseVertexList, 2))

		undirected = []

		#read in non-iso undirected graphs from n-1 vertices
		with open(filename) as file:
			edges = file.readlines()
		edges = [x.strip() for x in edges]

		#convert edges read in to points (i.e. read in [0,1,2,3] want [(0,1),(2,3)])
		for i in edges:
			pointList = []
			splitList = i.split(",")
			splitList.pop(len(splitList)-1)
			splitList = [int(x) for x in splitList]

			for j in range(0, len(splitList), 2):
				pointList.append((splitList[j], splitList[j+1]))
			undirected.append(pointList)

		#goes through all undirected non-iso graphs for n-1 and adds two edges to each one
		#two edges are vertex N-1 being added to two other vertices in the graph
		#adding vertex N-1 to the undirected non-iso graph in every way under H1 construction laws
		for i in undirected:
			for j in comb:
				baseGraph = copy.copy(i)
				baseGraph.append((newVertex, j[0]))
				baseGraph.append((newVertex, j[1]))

				edgeLists.append(baseGraph)

		return edgeLists

	def getAllGraph(self, N):
		#if n > 4 use n-1 graphs to generate non-isomorphic graphs for n
		if N > 4:
			edgeLists = self.inductiveGenerationH1Graphs(N)
		else:
			#create list of vertices (0, N)
			vertexList = list(range(0, N))

			#gets all the possible edgelist combinations on 2n-3 edges (all possible minimally rigid frameworks)
			comb = combinations(vertexList, 2)
			edgeNumber = 2*len(vertexList) - 3
			edgeLists = list(combinations(comb, edgeNumber))

		#create file to write edgeLists too
		filename = "n" + str(N) + ".csv"
		textFile = "n" + str(N) + ".txt"
		fileEdgeList = open(filename, "w")
		textEdgeList = open(textFile, "w")
		directedFormationFile = open("edges.csv", "w")

		#create first graph and add it to list of non-isomorphic undirected graphs
		firstGraph = nx.Graph()
		firstGraph.add_edges_from(edgeLists[0])
		nonIsoGraphList = [firstGraph]

		#add first edge list to list of non-isomorphic undirected graph edgelists
		nonIsoUndirected = [edgeLists[0]]

		#go through all undirected graphs
		for currentEdgeList in edgeLists:
			#if graph we are currently looking at is isomorphic to previous graph do nothing; otherwise add to nonIsoUndirected
			if self.checkUndirectedIsomorphic(currentEdgeList, nonIsoGraphList)[1] == False:
				nonIsoUndirected.append(currentEdgeList)

		#write edges in file
		headers = "source, sink\n"
		directedFormationFile.write(headers)
		total = 0

		#for loop goes through each non-isomorphic undirected graph
		for g in nonIsoUndirected:
			#write full non-isomorphic undirected graph edge lists to textEdgeList
			textEdgeList.write(str(g) + "\n")

			#writes individual edges of each non-isomorphic undirected graph to fileEdgeList
			for e in g:
				fileEdgeList.write(str(e[0]) + "," + str(e[1]) + ",")
			fileEdgeList.write("\n")

			#gets directed graphs for observed undirected graph
			diM = self.directedMatrix(g, int(N))

			directedFormationFile.write("new undirected graph \n")

			#create first graph and add it to list of non-isomorphic undirected graphs
			firstGraph = nx.DiGraph()
			firstGraph.add_edges_from(diM[0])

			#add first edge list to list of non-isomorphic undirected graph edgelists
			nonIsoDirectedGraphList = [firstGraph]
			directed = [diM[0]]

			#writes first formation to edges.csv file
			for k in diM[0]:
				directedFormationFile.write(str(k[0]) + "," + str(k[1]) + ",\n")
			directedFormationFile.write("\n")

			for j in diM:
				#if current formation is not isomorphic to any previous formations, and formation contains no cycles add to list
				if self.checkDirectedIsomorphic(j, nonIsoDirectedGraphList)[1] == False and not self.checkCycle(j, int(N)):
					directed.append(j)

					#write edges of formation to file
					for k in j:
						directedFormationFile.write(str(k[0]) + "," + str(k[1]) + ",\n")
					directedFormationFile.write("\n")
			total+=len(directed)
		#writes total number of all formations for some value of n
		directedFormationFile.write("total\n")
		directedFormationFile.write(str(total))

		directedFormationFile.close()

		return

if __name__ == '__main__':
	graphyGraph(sys.argv[1])