from itertools import combinations 
import sys
import networkx as nx
from networkx.algorithms import isomorphism

class graphyGraph:
    N = 0
    numAdd = 0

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

    def directedMatrix(self, temp, N):
        # matrix = [[0 for i in range(N)] for j in range(N)]
        tempOne = []
        tempTwo = []
        leader = 0
        co_leader = 0

        for i in temp:
            leader = i[0]
            co_leader = i[1]
            blah = []
            dictV = {}

            for k in range (N):
                dictV[k] = 0

            # dictV[leader]+=1

            for t in temp:
                if (not (t[0] == leader and t[1] == co_leader)) and ((t[0] == leader or t[0] == co_leader) or (t[1] == leader or t[1] == co_leader)):
                    if(t[0] == leader or t[0] == co_leader):
                        dictV[t[1]]+=1
                    else:
                        dictV[t[0]]+=1

            for j in range (0, len(temp)):
                if (temp[j][0] == leader or temp[j][0] == co_leader) and not (temp[j][0] == leader and temp[j][1] == co_leader): #need to check for temp[j][1] = leader/co?
                    blah.append((temp[j][1], temp[j][0]))
                    # dictV[temp[j][1]]+=1

                     # temp[j] = (temp[j][1], temp[j][0])
                else:
                    if dictV[temp[j][0]] < 2 or temp[j][1] == leader or temp[j][1] == co_leader:
                        blah.append(temp[j])
                        # dictV[temp[j][0]]+=1
                    else: #only follower case (check)
                        blah.append((temp[j][1], temp[j][0]))
                        dictV[temp[j][1]]+=1

            tempOne.append(blah)

        return tempOne



        # #construct the undirected matrix
        # for i in temp:
        #     matrix[i[0]][i[1]] = 1
        #     matrix[i[1]][i[0]] = 1

        # return matrix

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

    def getAllGraph(self, N):
        file = open("edges.csv", "w")

        tempList = []

        for i in range (int(N)):
            tempList.append(i)

        # tempList = [0, 1, 2, 3, 4]

        comb = combinations(tempList, 2)

        edgeNumber = 2*len(tempList) - 3

        edgeList = combinations(comb, edgeNumber) 

        tempy = []

        #only keep isomorphic graphs
        for i in edgeList:
            # print(i)
            if(self.isomorphism(i, tempy, N) == False):
                tempy.append(i)

        #prints all non-iso graphs
        # for i in tempy:
        #     print(i)

        #check cycle methods
        # listT = {(0, 1), (1, 2), (2, 0)}
        # print(self.checkCycle(listT, 4))

        #convert to directed matrix
        temp = []

        for i in tempy:
            # print(i)
            diM = self.directedMatrix(i, int(N))
            switch = []

            for j in diM:
                switch.append(j)
                temp.append(j)
                # print(j)

            # print("\n")
            # print(i)
            # temp.append(self.directedMatrix(i, int(N)))


        # tempCount = 0
        # for i in temp:
        #     print(i)

        finalList = []
        N = int(N)
        for i in temp:
            # print(i)
            if(not self.checkCycle(i, N)):
                finalList.append(i)

        # print("\n")

        # for i in finalList:
            # print(i)

        #write edges in file
        headers = "source, sink\n"
        file.write(headers)

        for i in finalList: 
            # print(i)
            for j in i:
                file.write(str(j[0]) + "," + str(j[1]) + ",\n")
            file.write("\n")

        file.close()

        return edgeList

if __name__ == '__main__':
    graphyGraph(sys.argv[1])