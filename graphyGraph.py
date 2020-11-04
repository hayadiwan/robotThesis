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

        self.getAllGraph(N)

    def countEdges(self, matrix, index):
        count = 0

        for i in range (N):
            if matrix[index][i] == 1:
                count+=1

        return count

    def isomorphism(self, edgeList, temp, N):
        numV = int(N)
        iso = False
        # tempList = []

        # temp = edgeList[0]
        # for i in edgeList:
        if len(temp) >= 1:
            for k in temp:
                G1 = nx.Graph()
                G2 = nx.Graph()

                G1.clear()
                G2.clear()

                # print(list(k))
                # print(edgeList)
                G1.add_nodes_from(range(0,numV))
                G2.add_nodes_from(range(0,numV))
                G1.add_edges_from(k)
                G2.add_edges_from(edgeList)

                GM = isomorphism.GraphMatcher(G2,G1)

                if(GM.is_isomorphic()):
                    iso = True

        return iso

    def countAppearances(self, leader, co_leader, temp, N):
        dictV = {}
        leaderSet = (leader, co_leader)

        for i in range (N):
            dictV[i] = 0

        for i in temp:
            if i != leaderSet:
                dictV[i[0]]+=1
        return dictV

    def countWrong(self, dictV, N, leader, co_leader):
        for i in range(N):
            if dictV[i] != 2 and i != leader and i != co_leader:
                # print(i)
                return False
        return True

    def findDegTwo(self, degree, N, leader, co_leader):
        for i in range (N):
            if degree[i] == 2 and outDegree[i] != 2:
                return i
        return -1

    def updateDegree(self, N, temp, finished):
        outDegree = {}

        for i in range(int(N)):
            outDegree[i] = 0

        for i in temp: 
            if finished[i[1]] == 1:
                outDegree[i[0]]+=1

        return outDegree

    def updateFinished(self, outDegree, finished, N):
        for i in range(int(N)):
            if outDegree[i] == 2:
                finished[i] = 1

        return finished

    def checkH1ConExists(self, leader, co_leader, temp, N):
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
            # print(leader)
            # print(co_leader, "\n")

            if self.checkH1ConExists(leader, co_leader, temp, N) == True:
                finished[leader] = 1
                finished[co_leader] = 1

                for j in temp:
                    if j[0] == leader or j[0] == co_leader:
                        directed.append((j[1], j[0]))
                        outDegree[j[1]]+=1
                    else:
                        directed.append(j)
                # print("directed", directed)

                outDegree = self.updateDegree(N, directed, finished)

                for k in range(N):
                    if outDegree[k] == 2:
                        finished[k] = 1

                # completed = [leader, co_leader]
                while(self.countWrong(outDegree, N, leader, co_leader) == False and self.compareFinished(prevFin, finished) == True):
                    # print(outDegree)
                    outDegree = self.updateDegree(N, directed, finished)
                    prevFin = copy.copy(finished)
                    finished = self.updateFinished(outDegree, finished, N)

                    for v in range(len(finished)):
                        if finished[v] == 1 and v != leader and v != co_leader:
                            for j in directed:
                                if j[0] == v and finished[j[1]] == 0:
                                    directed[directed.index(j)] = (j[1], j[0])
                                    outDegree[j[1]]+=1
                                    outDegree = self.updateDegree(N, directed, finished)
                                    finished = self.updateFinished(outDegree, finished, N)

                outDegree = self.updateDegree(N, directed, finished)
                if self.countWrong(outDegree, N, leader, co_leader) == True:
                    tempOne.append(directed)
                for i in range(int(N)):
                    # degree[i] = 0
                    outDegree[i] = 0
        return tempOne

    # def checkIso(self, degreeList, temp, N):

    def checkIso(self, degreeList, temp, N):
        degree = {}
        newList = []
        # print(temp)

        for i in range(int(N)):
            degree[i] = 0

        for i in temp:
            # print(degree[i[0]])
            degree[i[0]]+=1
            degree[i[1]]+=1

        for i in range(int(N)):
            newList.append(degree[i])

        newList.sort()

        if newList not in degreeList:
            degreeList.append(newList)

        # print(newList)
        return degreeList

    def checkDirectedIso(self, degreeList, temp, N):
        degIn = {}
        degOut = {}
        newList = []

        for i in range(int(N)):
            degIn[i] = 0
            degOut[i] = 0

        for i in temp:
            degOut[i[0]]+=1
            degIn[i[1]]+=1

        for i in range(int(N)):
            newList.append((degIn[i], degOut[i]))

        newList.sort()

        if newList not in degreeList:
            degreeList.append(newList)

        # print(newList)
        return degreeList


    def findCycle(self, start, tempV, matrix, rows):
        for j in range (rows):
            if(matrix[start][j] == 1):
                if j in tempV:
                    return True;
                else:
                    tempV.append(j)
                    return self.findCycle(j, tempV, matrix, rows)
        return False

    def checkCycle(self, temp, N):
        rows, cols = (N, N) 
        matrix = [[0 for i in range(cols)] for j in range(rows)]

        for i in temp:
            coord1 = i[0]
            coord2 = i[1]

            matrix[coord1][coord2] = 1

        for i in range (rows):
            for j in range (cols):
                if(matrix[i][j] == 1):
                    tempV = []
                    tempV.append(i)
                    tempV.append(j)

                    if(self.findCycle(j, tempV, matrix, rows)):
                        print("Cycle!")

                        return True
        return False

    def removeFlexible(self, N, edgeList):
        counts = np.zeros(N)

        for i in edgeList:
            counts[i[0]]+=1
            counts[i[1]]+=1

        for i in counts:
            if i == 1:
                return False

        return True

    def getNonIsomorphic(self, N):
        N = int(N)
        tempList = []
        edgeList = []
        temp = []
        filename = "n" + str(N-1) + ".csv"

        fileEdges = open(filename, "r")

        newVertex = N-1

        for i in range (int(N-1)):
            tempList.append(i)

        comb = combinations(tempList, 2)

        list1 = []

        #for n = 5
        # list1.append([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)])

        #for n = 6
        # list1 = [[(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4)], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 4), (3, 4)]]
       
        #for n = 7
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 1)])
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2)])
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 2), (5, 3)])
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4), (5, 0), (5, 3)])
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4), (5, 1), (5, 2)])
        # list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4), (5, 3), (5, 4)])

       #for n = 8
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 1), (6, 0), (6, 1)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 1), (6, 0), (6, 2)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 1), (6, 2), (6, 3)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2), (6, 0), (6, 2)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2), (6, 0), (6, 3)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2), (6, 1), (6, 2)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2), (6, 2), (6, 3)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 0), (5, 2), (6, 3), (6, 4)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 2), (5, 3), (6, 2), (6, 3)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 2), (5, 3), (6, 2), (6, 4)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (5, 2), (5, 3), (6, 4), (6, 5)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4), (5, 0), (5, 3), (6, 0), (6, 4)])
        list1.append([(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (2, 4), (5, 0), (5, 3), (6, 4), (6, 5)])

        combList = []
        for j in comb:
            combList.append(j)

        for i in list1:
            for j in combList:
                temp = copy.copy(i)
                temp.append((newVertex, j[0]))
                temp.append((newVertex, j[1]))

                edgeList.append(temp)

        return edgeList

    def getAllGraph(self, N):
        if int(N) > 4:
            edgeList = self.getNonIsomorphic(N)
        else:
            tempList = []

            for i in range (int(N)):
                tempList.append(i)

            comb = combinations(tempList, 2)

            edgeNumber = 2*len(tempList) - 3

            edgeList = combinations(comb, edgeNumber) 

        tempy = []

        filename = "n" + N + ".csv"
        fileEdgeList = open(filename, "w")
        file = open("edges.csv", "w")

        #only keep isomorphic graphs
        index = 0
        degreeList = []
        for i in edgeList:
            index+=1
            # if(self.isomorphism(i, tempy, N) == False and self.removeFlexible(self.N, i) == True):
            #     tempy.append(i)
            prevList = copy.copy(degreeList)
            degreeList = self.checkIso(degreeList, i, N)

            if(self.removeFlexible(self.N, i) == True and (len(degreeList) != len(prevList))):
                #DO DIRECTED HERE AND IF NO DIRECTED GRAPHS ADDED DEGREELIST = PREVLIST
                # print("here")
                tempy.append(i)
            else:
                degreeList = copy.copy(prevList)

        #convert to directed matrix
        temp = []

        #write edges in file
        headers = "source, sink\n"
        file.write(headers)

        for i in tempy:
            print(i)
            for j in i:
                fileEdgeList.write(str(j[0]) + "," + str(j[1]) + ",")
            fileEdgeList.write("\n")
            degreeList = []
            diM = self.directedMatrix(i, int(N))
            file.write("new undirected graph \n")
            for j in diM:
                prevList = copy.copy(degreeList)
                degreeList = self.checkDirectedIso(degreeList, j, N)

                if len(degreeList) != len(prevList) and not self.checkCycle(j, int(N)):
                    temp.append(j)
                    for k in j:
                        file.write(str(k[0]) + "," + str(k[1]) + ",\n")
                    file.write("\n")
                else: 
                    degreeList = copy.copy(prevList)

        file.write("total\n")
        file.write(str(len(temp)))

        file.close()

        return temp

if __name__ == '__main__':
    graphyGraph(sys.argv[1])
