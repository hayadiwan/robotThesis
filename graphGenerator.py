from itertools import combinations 
import sys
import networkx as nx
import numpy as np
import copy

class graphGenerator:
    N = 0
    numAdd = 0
    storedList = []

    def __init__(self, N):
        self.N = int(N)
        self.getAllGraph(N)

    def countWrong(self, dictV, N, leader, co_leader):
        #goes through vertices and checks to see whether there is an unfinished follower
        for i in range(N):
            if dictV[i] != 2 and i != leader and i != co_leader:
                return False
        return True

    def findDegTwo(self, degree, N, leader, co_leader):
        #finds vertices that have degree two and don't yet have out degree 2
        for i in range (N):
            if degree[i] == 2 and outDegree[i] != 2:
                return i
        return -1

    def updateDegree(self, N, temp, finished):
        outDegree = {}

        for i in range(int(N)):
            outDegree[i] = 0

        #if the vA is connected to vB and vB has been visited then increase the out degree of vA
        for i in temp: 
            if finished[i[1]] == 1:
                outDegree[i[0]]+=1

        return outDegree

    def updateFinished(self, outDegree, finished, N):
        #goes through vertices and counts which ones have 2 outgoing edges
        for i in range(int(N)):
            if outDegree[i] == 2:
                finished[i] = 1

        return finished

    def checkH1ConExists(self, leader, co_leader, temp, N):
        #goes through all vertices and checks to see if leader/co-leader have a common vertex for henneberg construction
        for i in range(int(N)):
            if i != leader and i != co_leader:
                oneLead = (leader, i)
                twoLead = (i, leader)

                oneCo = (co_leader, i)
                twoCo = (i, co_leader)

                countTri = 0

                for j in temp:
                    if j == oneLead or j == twoLead or j == oneCo or j == twoCo:
                        countTri+=1

                if countTri == 2:
                    return True
        return False

    def compareFinished(self, prevFin, finished):
        #if lists are not the same return true
        for i in range (len(finished)):
            if finished[i] != prevFin[i]:
                return True
        return False

    def directedMatrix(self, temp, N):
        degree = {}
        outDegree = {}
        directed = []
        tempOne = []
        prevFin = np.zeros(N)

        for i in range(int(N)):
            degree[i] = 0
            outDegree[i] = 0

        #count degree of all vertices in UNDIRECTED graph
        for i in temp:
            degree[i[0]]+=1
            degree[i[1]]+=1


        for i in temp:
            directed = []
            finished = np.zeros(int(N))
            leader = i[0]
            co_leader = i[1]

            #check if valid construction exists, if yes continue if no do not
            if self.checkH1ConExists(leader, co_leader, temp, N) == True:
                #leader and co-leader start finished
                finished[leader] = 1
                finished[co_leader] = 1

                #goes through all neighbors of leader and co-leader and reverses edges
                for j in temp:
                    if j[0] == leader or j[0] == co_leader:
                        directed.append((j[1], j[0]))
                        outDegree[j[1]]+=1
                    else:
                        directed.append(j)

                #update degree method updates out degree of every vertex pointing to a "finished" vertex
                outDegree = self.updateDegree(N, directed, finished)

                #if out degree = 2 then it is finished
                for k in range(N):
                    if outDegree[k] == 2:
                        finished[k] = 1

                #while there is still an unfinished vertex continue
                #compareFinished will make sure that a new vertex is added after every turn (this guarantees H1 construction)
                while(self.countWrong(outDegree, N, leader, co_leader) == False and self.compareFinished(prevFin, finished) == True):
                    outDegree = self.updateDegree(N, directed, finished)
                    prevFin = copy.copy(finished)
                    finished = self.updateFinished(outDegree, finished, N)

                    #go through all finished vertices and reverse their neighbors
                    for v in range(len(finished)):
                        if finished[v] == 1 and v != leader and v != co_leader:
                            for j in directed:
                                if j[0] == v and finished[j[1]] == 0:
                                    directed[directed.index(j)] = (j[1], j[0])
                                    outDegree[j[1]]+=1
                                    #update out degree of all vertices and update which vertices are finished after edges are reversed
                                    outDegree = self.updateDegree(N, directed, finished)
                                    finished = self.updateFinished(outDegree, finished, N)

                outDegree = self.updateDegree(N, directed, finished)

                #if there are no "wrong" vertices (followers that don't have out degree = 2) then directed graph is added to tempOne
                if self.countWrong(outDegree, N, leader, co_leader) == True:
                    tempOne.append(directed)
                for i in range(int(N)):
                    outDegree[i] = 0

        #return tempOne -> list of all directed graphs under one undirected graph
        return tempOne

    def checkIso(self, degreeList, temp, N):
        degree = {}

        for i in range(int(N)):
            degree[i] = 0

        #counts degree of each vertex in undirected framework
        for i in temp:
            degree[i[0]]+=1
            degree[i[1]]+=1

        #takes all dictionary (degree) values and converts them to list format
        newList = list(degree.values())
        newList.sort()

        #check if degree list has already been seen (if yes then this graph is isomorphic to another)
        if newList not in degreeList:
            degreeList.append(newList)

        return degreeList

    def checkDirectedIso(self, degreeList, temp, N):
        degIn = {}
        degOut = {}
        newList = []

        for i in range(int(N)):
            degIn[i] = 0
            degOut[i] = 0

        #count in and out degree for every vertex
        for i in temp:
            degOut[i[0]]+=1
            degIn[i[1]]+=1

        #add in and out degree as a set to newList
        for i in range(int(N)):
            newList.append((degIn[i], degOut[i]))

        newList.sort()

        #if the same list of in and out degrees has not been seen before then graph is non-isomorphic to other graphs 
        if newList not in degreeList:
            degreeList.append(newList)

        return degreeList

    def checkCycle(self, directed, N):
        #constructs directed graph
        G = nx.DiGraph(directed)

        #gets all cycles from directed graph
        cycles = list(nx.simple_cycles(G))

        #if len(cycles) is 0 there were no
        if len(cycles) == 0:
            return False
        else:
            return True

    def getNonIsomorphic(self, N):
        N = int(N)
        tempList = []
        edgeList = []
        temp = []
        filename = "n" + str(N-1) + ".csv"
        newVertex = N-1

        for i in range (int(N-1)):
            tempList.append(i)

        #gets all combinations of 2 vertices (0, n-1)
        comb = combinations(tempList, 2)

        undirected = []

        #read in non-iso undirected graphs from n-1 vertices
        with open(filename) as file:
            edges = file.readlines()
        edges = [x.strip() for x in edges]

        #adds each non-iso undirected graph to undirected list by reading in from file
        for i in edges:
            pointList = []
            splitList = i.split(",")
            splitList.pop(len(splitList)-1)
            splitList = [int(x) for x in splitList]

            for j in range(0, len(splitList), 2):
                pointList.append((splitList[j], splitList[j+1]))
            undirected.append(pointList)

        #puts possible 2 vertex combos in array format
        combList = []
        for j in comb:
            combList.append(j)

        #goes through all undirected non-iso graphs for n-1 and adds two edges to each one
        #two edges are vertex N-1 being added to two other vertices in the graph
        #basically adding vertex N-1 to the undirected non-iso graph in every way under H1 construction laws
        for i in undirected:
            for j in combList:
                temp = copy.copy(i)
                temp.append((newVertex, j[0]))
                temp.append((newVertex, j[1]))

                edgeList.append(temp)

        return edgeList

    def getAllGraph(self, N):
        #if n > 4 use n-1 graphs to generate non-isomorphic graphs for n
        if int(N) > 4:
            edgeList = self.getNonIsomorphic(N)
        else:
            tempList = []

            for i in range (int(N)):
                tempList.append(i)

            #gets all the possible edgelist combinations 
            comb = combinations(tempList, 2)
            edgeNumber = 2*len(tempList) - 3
            edgeList = combinations(comb, edgeNumber) 

        nonIsoUndirected = []

        filename = "n" + N + ".csv"
        textFile = "n" + N + ".txt"
        fileEdgeList = open(filename, "w")
        textEdgeList = open(textFile, "w")
        file = open("edges.csv", "w")

        #only keep isomorphic graphs
        index = 0
        degreeList = []
        for i in edgeList:
            index+=1
            prevList = copy.copy(degreeList)
            degreeList = self.checkIso(degreeList, i, N)

            #if degreeList = prevList then no new degree set was added (means the graph checked was iso to another)
            if len(degreeList) != len(prevList):
                nonIsoUndirected.append(i)

        #convert to directed matrix
        directed = []

        #write edges in file
        headers = "source, sink\n"
        file.write(headers)

        #for loop goes through each non-isomorphic undirected graph
        for i in nonIsoUndirected:
            textEdgeList.write(str(i) + "\n")
            for j in i:
                fileEdgeList.write(str(j[0]) + "," + str(j[1]) + ",")
            fileEdgeList.write("\n")

            degreeList = []

            #gets directed graphs for observed undirected graph
            diM = self.directedMatrix(i, int(N))
            file.write("new undirected graph \n")

            #goes through each directed graph for the observed undirected graph
            for j in diM:
                prevList = copy.copy(degreeList)
                degreeList = self.checkDirectedIso(degreeList, j, N)

                #same process as earlier for isomorphism and degree list
                #if directed graph is not iso to another and doesn't have a cycle add it to the list
                if len(degreeList) != len(prevList) and not self.checkCycle(j, int(N)):
                    directed.append(j)
                    for k in j:
                        file.write(str(k[0]) + "," + str(k[1]) + ",\n")
                    file.write("\n")
                else: 
                    degreeList = copy.copy(prevList)

        file.write("total\n")
        file.write(str(len(directed)))

        file.close()

        return directed

if __name__ == '__main__':
    graphGenerator(sys.argv[1])