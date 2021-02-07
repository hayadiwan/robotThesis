import sys
import numpy as np
import copy
import math

class errorToRMSE:
	def __init__(self, distFile, N, directory):
		self.distFile = directory + "/" + distFile
		self.N = int(N)
		self.directory = directory

		self.sortData()

	def convertToAsymMatrix(self, table):
		#finds assymetric matrix 
		L = np.zeros([self.N, self.N], dtype = float)

		#since edge & non-edge, put a 1 in every spot in half of matrix (and none when i == j)
		for i in range (self.N):
			for j in range(self.N):
				if L[i][j] == 0 and L[j][i] == 0 and i != j:
					L[j][i] = 1

		return L

	def calcError(self, sumMatrix, firstTable, secondTable, L):
		#calculates error, squares it and adds it to sum
		for i in range(self.N):
			for j in range(self.N):
				if L[i][j] == 1:
					error = abs((float(secondTable[i][j]) - float(firstTable[i][j])) / float(firstTable[i][j]))
					sumMatrix[i][j]+=math.pow(error, 2)

		return sumMatrix


	def sortData(self):
		sumMatrix = np.zeros([self.N, self.N], dtype = float)
		correct = False
		 
		#reads in lines of file passed in
		with open(self.distFile) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		startIndex, iteration = 0, 0
		firstTable, secondTable = [], []

		#get height of the matrix
		addLines = self.N

		#reads in first matrix
		for i in range (startIndex+1, startIndex+addLines+1):
			splitLine = content[i].split(",")
			splitLine = splitLine[2:(self.N+2)]
			firstTable.append(splitLine)

		L = self.convertToAsymMatrix(firstTable)

		#if there is only one matrix return the only edge there
		for i in range (self.N+1, len(content)):
			splitLine = content[i-1].split(",")

			#identifies second matrix
			if "iteration" == splitLine[0]:
				splitLine = content[i].split(",")
				iteration = int(splitLine[0])

				for j in range (i, i+addLines+1):
					splitLine = content[j].split(",")
					splitLine = splitLine[2:(self.N+2)]
					secondTable.append(splitLine)

				sumMatrix = self.calcError(sumMatrix, firstTable, secondTable, L)

			secondTable = []


		#finds name of edge to write to file
		splitDir = self.directory.split("/")
		splitInit = splitDir[-1].split("_")

		graphNum = "_" + splitInit[2]
		edgeName = "rmse for " + graphNum + " rand" + splitInit[3] + " " + splitInit[1] + ":"

		newDir = ""

		#identifies correct directory to print info too
		for i in range (0, len(splitDir)-1):
			newDir+=(splitDir[i] + "/")
		newDir+=graphNum

		#write name of edge to file
		rmseFile = open(newDir + "/" + "rmseError.csv", "a")
		rmseFile.write(edgeName + "\n")

		#divides each error sum by num iterations and then takes square root = RMSD
		#writes RMSD value to file
		for i in range(self.N):
			for j in range(self.N):
				sumMatrix[i][j] = math.sqrt(sumMatrix[i][j] / iteration)
				rmseFile.write(str(sumMatrix[i][j]) + ",")
			rmseFile.write("\n")
		rmseFile.write("\n")

if __name__ == '__main__':
    errorToRMSE(sys.argv[1], sys.argv[2], sys.argv[3])